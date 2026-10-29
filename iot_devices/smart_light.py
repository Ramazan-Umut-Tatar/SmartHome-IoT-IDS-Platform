import json
import time
import paho.mqtt.client as mqtt

Broker = "localhost"
Port = 1883
Topic = "smart_home/light/status"

# paho-mqtt v2 uyumlu istemci tanımı
client = mqtt.Client(
    client_id="SmartLight_Sim", callback_api_version=mqtt.CallbackAPIVersion.VERSION1
)

client.connect(Broker, Port, 60)

print("Akıllı Aydınlatma simülasyonu başlatıldı...")
try:
  while True:
    data = {"device": "light", "state": "OFF"}
    client.publish(Topic, json.dumps(data))
    time.sleep(10)
except KeyboardInterrupt:
  client.disconnect()