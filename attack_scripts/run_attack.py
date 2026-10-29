import paho.mqtt.client as mqtt
import json
import time

# Broker'a bağlan
client = mqtt.Client()
client.connect("127.0.0.1", 1883, 60)

print("[SALDIRGAN] Sisteme sızıldı, zararlı paketler gönderiliyor...\n")

# 1. Saldırı: R002 (Data Spoofing) kuralını tetikler
print("-> Termostata 75 derece (sahte yüksek sıcaklık) verisi enjekte ediliyor...")
client.publish("smart_home/thermostat/data", json.dumps({"temperature": 75}))
time.sleep(2)

# 2. Saldırı: R001 (Yetkisiz Komut) kuralını tetikler
print("-> Akıllı kapı kilidine yetkisiz 'force_open' komutu yollanıyor...")
client.publish("smart_home/lock/data", json.dumps({"action": "force_open", "user": "hacker"}))
time.sleep(2)

# 3. Saldırı: R004 (Aşırı Güç Tüketimi / Botnet) kuralını tetikler
print("-> Enerji sayacına 5000 Watt'lık aşırı yük verisi basılıyor...")
client.publish("smart_home/energy/data", json.dumps({"power_watt": 5000}))
time.sleep(1)

client.disconnect()
print("\n[SALDIRGAN] Saldırı tamamlandı ve çıkış yapıldı.")