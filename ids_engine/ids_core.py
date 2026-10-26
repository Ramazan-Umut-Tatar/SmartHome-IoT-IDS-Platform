import json
import re
import paho.mqtt.client as mqtt
from datetime import datetime

# Kuralları yükleyen fonksiyon
def load_rules():
    with open('rules.json', 'r') as file:
        return json.load(file)['rules']

RULES = load_rules()

# MQTT'deki '+' wildcard karakterini regex'e uyarlayan yardımcı fonksiyon
def topic_matches(rule_topic, msg_topic):
    regex_topic = rule_topic.replace('+', '[^/]+')
    return re.fullmatch(regex_topic, msg_topic) is not None

def on_connect(client, userdata, flags, rc):
    print(f"[INFO] MQTT Broker'a bağlanıldı (Kod: {rc})")
    client.subscribe("smart_home/#")
    print("[INFO] 'smart_home/#' konusu dinleniyor...")

def on_message(client, userdata, msg):
    # Sonsuz döngüyü önlemek için kendi ürettiğimiz alarmları yoksayıyoruz
    if msg.topic == "smart_home/alerts":
        return
        
    try:
        payload = json.loads(msg.payload.decode('utf-8'))
    except json.JSONDecodeError:
        print(f"[UYARI] Geçersiz JSON formatı: {msg.topic}")
        return

    # Gelen mesajı tüm kurallardan geçir
    for rule in RULES:
        if topic_matches(rule['topic'], msg.topic):
            is_violation = False
            
            # Regex Kontrolü (Yetkisiz komut vb.)
            if rule['condition_type'] == 'regex':
                payload_str = json.dumps(payload)
                if re.search(rule['pattern'], payload_str):
                    is_violation = True
                    
            # Eşik Değer Kontrolü (Sensör manipülasyonu vb.)
            elif rule['condition_type'] == 'threshold':
                key = rule['key']
                if key in payload:
                    val = payload[key]
                    if isinstance(val, (int, float)) and val > rule['max_limit']:
                        is_violation = True
                        
            # İhlal tespit edilirse alarm üret
            if is_violation:
                alert = {
                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "rule_id": rule['id'],
                    "rule_name": rule['name'],
                    "severity": rule['severity'],
                    "trigger_topic": msg.topic,
                    "payload_snapshot": payload
                }
                print(f"[ALARM] {rule['severity']} - {rule['name']} algılandı! Topic: {msg.topic}")
                client.publish("smart_home/alerts", json.dumps(alert))

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

# Eğer kodu kendi bilgisayarından test ediyorsan "localhost", 
# Docker içinden çalıştıracaksan "mqtt_broker" yazmalısın.
client.connect("localhost", 1883, 60)

print("[INFO] IDS Motoru başlatılıyor...")
client.loop_forever()