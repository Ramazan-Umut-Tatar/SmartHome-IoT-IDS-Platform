import paho.mqtt.client as mqtt
import json
import os

script_dir = os.path.dirname(os.path.abspath(__file__))
rules_path = os.path.join(script_dir, "rules.json")

with open(rules_path, "r") as f:
    rules_data = json.load(f)

def on_connect(client, userdata, flags, rc):
    if rc == 0:
        print("✅ Broker'a başarıyla bağlanıldı!")
        client.subscribe("smart_home/#")
        print("📡 ABONELİK TAMAM: 'smart_home/#' dinleniyor...")
    else:
        print(f"❌ Bağlantı başarısız, kod: {rc}")

def on_message(client, userdata, msg):
    payload = msg.payload.decode()
    topic = msg.topic
    print(f"📥 [GELEN TRAFİK] Konu: {topic} | İçerik: {payload}")
    
    for rule in rules_data["rules"]:
        if rule["forbidden_pattern"] in payload:
            print(f"\n🚨 [ALARM! ALARM!] Kural İhlali Tespit Edildi: {rule['name']} | Konu: {topic} | İçerik: {payload}\n")

client = mqtt.Client("IDS_Engine")
client.on_connect = on_connect
client.on_message = on_message

print("🔌 MQTT Broker'a bağlanılıyor (127.0.0.1:1883)...")
# localhost yerine 127.0.0.1 yaptık
client.connect("127.0.0.1", 1883, 60)

print("IDS Motoru aktif, trafik bekleniyor...")
client.loop_forever()