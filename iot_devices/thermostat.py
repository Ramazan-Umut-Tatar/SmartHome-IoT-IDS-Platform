import paho.mqtt.client as mqtt
import time
import json
import random

Broker = "127.0.0.1"  # doğrudan IP adresi yazıyoruz
Port = 1883
Topic = "smart_home/thermostat/status"

client = mqtt.Client("Thermostat_Sim")
client.connect(Broker, Port, 60)

print("Termostat simülasyonu başlatıldı...")
try:
    while True:
        data = {
            "device": "thermostat",
            "temperature": round(random.uniform(20.0, 26.0), 2),
            "status": "ACTIVE"
        }
        client.publish(Topic, json.dumps(data))
        print(f"Gönderildi: {data}")
        time.sleep(5)
except KeyboardInterrupt:
    print("Termostat durduruldu.")
    client.disconnect()