import paho.mqtt.client as mqtt
import time
import json

Broker = "localhost"
Port = 1883
Topic = "smart_home/lock/status"

def on_message(client, userdata, msg):
    print(f"Kilit komut alındı: {msg.payload.decode()}")

client = mqtt.Client("SmartLock_Sim")
client.on_message = on_message
client.connect(Broker, Port, 60)
client.subscribe("smart_home/lock/command")

print("Akıllı Kilit simülasyonu başlatıldı ve komutlar dinleniyor...")
client.loop_start()

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    client.loop_stop()
    client.disconnect()