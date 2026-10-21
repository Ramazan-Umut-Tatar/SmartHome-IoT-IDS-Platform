import paho.mqtt.client as mqtt
import time
import json

Broker = "localhost"
Port = 1883
Topic = "smart_home/light/status"

client = mqtt.Client("SmartLight_Sim")
client.connect(Broker, Port, 60)

print("Akıllı Aydınlatma simülasyonu başlatıldı...")
try:
    while True:
        data = {"device": "light", "state": "OFF"}
        client.publish(Topic, json.dumps(data))
        time.sleep(10)
except KeyboardInterrupt:
    client.disconnect()