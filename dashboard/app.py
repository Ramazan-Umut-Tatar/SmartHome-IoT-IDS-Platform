# Dosya Yolu: dashboard/app.py
import os
import csv
import io
import json
import sqlite3
import logging
from collections import deque
from flask import Flask, render_template, Response
from flask_socketio import SocketIO, emit
import paho.mqtt.client as mqtt

# --- CONFIG ---
MQTT_BROKER = "127.0.0.1"
MQTT_PORT = 1883
MQTT_TOPIC_ALL = "smart_home/#"
MQTT_TOPIC_ALERTS = "smart_home/alerts"

# Veritabanı dosyasını başkasının klasörüne dokunmamak için dashboard/ içine kaydediyoruz
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "alerts.db")

app = Flask(__name__)
app.config['SECRET_KEY'] = 'sentinelhome-soc-secret-key'
socketio = SocketIO(app, cors_allowed_origins="*")

# --- BELLEK YÖNETİMİ VE İSTATİSTİKLER ---
recent_alerts = deque(maxlen=50)
latest_device_data = {}
stats = {
    "total_messages": 0,
    "total_alerts": 0,
    "active_devices": 0
}
mqtt_connected = False

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# --- SQLITE VERİTABANI KURULUMU ---
def init_db():
    """Alarmları kalıcı olarak saklamak için SQLite tablosunu oluşturur."""
    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS alerts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT,
                    rule_id TEXT,
                    rule_name TEXT,
                    severity TEXT,
                    trigger_topic TEXT,
                    payload_snapshot TEXT
                )
            ''')
            conn.commit()
    except Exception as e:
        logging.error(f"Veritabanı başlatma hatası: {e}")

def save_alert_to_db(alert_data):
    """Yakalanan IDS alarmını SQLite veritabanına yazar."""
    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO alerts (timestamp, rule_id, rule_name, severity, trigger_topic, payload_snapshot)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (
                alert_data.get("timestamp", ""),
                str(alert_data.get("rule_id", "")),
                alert_data.get("rule_name", ""),
                alert_data.get("severity", ""),
                alert_data.get("trigger_topic", ""),
                json.dumps(alert_data.get("payload_snapshot", {}), ensure_ascii=False)
            ))
            conn.commit()
    except Exception as e:
        logging.error(f"Veritabanına alarm yazılırken hata: {e}")

# --- MQTT FONKSİYONLARI ---
def on_connect(client, userdata, flags, rc):
    global mqtt_connected
    if rc == 0:
        mqtt_connected = True
        logging.info("MQTT Broker'a başarıyla bağlanıldı!")
        client.subscribe(MQTT_TOPIC_ALL)
        socketio.emit('mqtt_status', {'status': 'connected'})
    else:
        mqtt_connected = False
        logging.error(f"Bağlantı hatası! Hata kodu: {rc}")
        socketio.emit('mqtt_status', {'status': 'disconnected'})

def on_disconnect(client, userdata, rc):
    global mqtt_connected
    mqtt_connected = False
    logging.warning("MQTT Broker ile bağlantı koptu! Yeniden bağlanmaya çalışılıyor...")
    socketio.emit('mqtt_status', {'status': 'disconnected'})

def on_message(client, userdata, msg):
    try:
        payload = msg.payload.decode('utf-8')
        topic = msg.topic
        
        # Gelen verinin JSON olup olmadığını güvenli şekilde kontrol et
        try:
            data = json.loads(payload)
        except json.JSONDecodeError:
            # Eğer JSON değilse (örneğin düz metin komutlar), sözlüğe çevir
            data = {"raw_message": payload}

        # 1) Gelen mesaj IDS Alarmı ise
        if topic == MQTT_TOPIC_ALERTS:
            stats["total_alerts"] += 1
            recent_alerts.appendleft(data)
            save_alert_to_db(data)
            
            socketio.emit('new_alert', data)
            socketio.emit('stats_update', stats)
            logging.warning(f"🚨 IDS ALARMI [{data.get('severity')}]: {data.get('rule_name')} -> {data.get('trigger_topic')}")
        
        # 2) Gelen mesaj Normal IoT Cihaz Verisi veya Komut ise
        elif topic.startswith("smart_home/"):
            stats["total_messages"] += 1
            device_id = data.get("device_id", topic.split('/')[1] if len(topic.split('/')) > 1 else topic)
            latest_device_data[device_id] = {
                "topic": topic,
                "payload": data
            }
            stats["active_devices"] = len(latest_device_data)
            
            socketio.emit('device_update', {
                'device_id': device_id,
                'topic': topic,
                'data': data
            })
            socketio.emit('stats_update', stats)
            logging.info(f"Cihaz Verisi ({device_id}): {data}")

    except Exception as e:
        logging.error(f"Mesaj işlenirken beklenmeyen hata: {e}")


try:
    mqtt_client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1)
except AttributeError:
    mqtt_client = mqtt.Client()

mqtt_client.on_connect = on_connect
mqtt_client.on_disconnect = on_disconnect
mqtt_client.on_message = on_message

def start_mqtt():
    try:
        mqtt_client.connect(MQTT_BROKER, MQTT_PORT, 60)
        mqtt_client.loop_start()
    except Exception as e:
        logging.error(f"MQTT Broker başlatılamadı: {e}. Docker'ın çalıştığından emin ol.")

# --- SOCKET.IO OLAYLARI ---
@socketio.on('connect')
def handle_client_connect():
    emit('mqtt_status', {'status': 'connected' if mqtt_connected else 'disconnected'})
    emit('stats_update', stats)
    for dev_id, info in latest_device_data.items():
        emit('device_update', {'device_id': dev_id, 'topic': info['topic'], 'data': info['payload']})
    for alert in reversed(list(recent_alerts)):
        emit('new_alert', alert)

# --- FLASK ROTALARI ---
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/export_csv')
def export_csv():
    """SQLite'daki tüm geçmiş alarmları CSV dosyası olarak indirir."""
    output = io.StringIO()
    writer = csv.writer(output)
    # CSV Başlık Satırı
    writer.writerow(['ID', 'Zaman', 'Kural ID', 'Kural Adi', 'Ciddiyet', 'Hedef Topic', 'Paket Icerigi'])
    
    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT id, timestamp, rule_id, rule_name, severity, trigger_topic, payload_snapshot FROM alerts ORDER BY id DESC')
            for row in cursor.fetchall():
                writer.writerow(row)
    except Exception as e:
        logging.error(f"CSV dışa aktarma hatası: {e}")

    output.seek(0)
    return Response(
        output.getvalue().encode('utf-8-sig'), # Excel'de Türkçe karakterlerin düzgün çıkması için utf-8-sig
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment;filename=sentinelhome_ids_alarmlari.csv"}
    )

if __name__ == '__main__':
    init_db()
    start_mqtt()
    socketio.run(app, host='0.0.0.0', port=5001, debug=True)
