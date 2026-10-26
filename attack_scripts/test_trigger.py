import paho.mqtt.client as mqtt
import json
import time

# Broker'a bağlan (ids_core.py ile aynı adresi kullan)
client = mqtt.Client()
client.connect("localhost", 1883, 60)

# 1. Senaryo: Normal Veri Akışı (Alarm ÜRETMEMELİ)
print("[TEST 1] Normal termostat verisi gönderiliyor (24°C)...")
client.publish("smart_home/living_room/thermostat", json.dumps({"temperature": 24}))
time.sleep(2)

# 2. Senaryo: Data Spoofing Saldırısı (R002 Kuralını TETİKLEMELİ)
print("[TEST 2] Sahte yüksek sıcaklık verisi enjekte ediliyor (60°C)...")
client.publish("smart_home/bedroom/thermostat", json.dumps({"temperature": 60}))
time.sleep(2)

# 3. Senaryo: Yetkisiz Komut Gönderimi (R001 Kuralını TETİKLEMELİ)
print("[TEST 3] Akıllı kilide yetkisiz 'unlock' komutu gönderiliyor...")
client.publish("smart_home/front_door/lock", json.dumps({"command": "unlock", "user": "unknown"}))
time.sleep(1)

client.disconnect()
print("Test mesajları gönderildi.")