import json
import re
import os
import paho.mqtt.client as mqtt
from datetime import datetime

# Kuralları yükleyen fonksiyon (Dosya yolu dinamik hale getirildi)
def load_rules():
    # Çalıştığımız dizin neresi olursa olsun rules.json dosyasını doğru bulmasını sağlar
    base_dir = os.path.dirname(os.path.abspath(__file__))
    rules_path = os.path.join(base_dir, 'rules.json')
    
    with open(rules_path, 'r', encoding='utf-8') as file:
        return json.load(file)['rules']

RULES = load_rules()

def topic_matches(rule_topic, msg_topic):
    regex_topic = rule_topic.replace('+', '[^/]+')
    return re.fullmatch(regex_topic, msg_topic) is not None

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("[INFO] MQTT Broker'a bağlanıldı (Kod: 0)")
        client.subscribe("smart_home/#")
        print("[INFO] 'smart_home/#' konusu dinleniyor...")
    else:
        print(f"[HATA] Bağlantı başarısız oldu. Kod: {rc}")

def on_message(client, userdata, msg):
    if msg.topic == "smart_home/alerts":
        return
        
    try:
        raw_payload = msg.payload.decode('utf-8')
        
        # Gelen verinin JSON olup olmadığını kontrol et, değilse metin olarak sözlüğe çevir
        try:
            payload = json.loads(raw_payload)
        except json.JSONDecodeError:
            payload = {"raw_message": raw_payload}
            
    except Exception:
        return

    for rule in RULES:
        if topic_matches(rule['topic'], msg.topic):
            is_violation = False
            
            if rule['condition_type'] == 'regex':
                payload_str = json.dumps(payload)
                if re.search(rule['pattern'], payload_str, re.IGNORECASE):
                    is_violation = True
                    
            elif rule['condition_type'] == 'threshold':
                key = rule.get('key')
                if key and key in payload:
                    val = payload[key]
                    if isinstance(val, (int, float)) and val > rule['max_limit']:
                        is_violation = True
                        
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


# Paho-MQTT sürüm farklılıklarını tolere etmek için temel client
client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

print("[INFO] IDS Motoru başlatılıyor...")
client.connect("localhost", 1883, 60)
client.loop_forever()