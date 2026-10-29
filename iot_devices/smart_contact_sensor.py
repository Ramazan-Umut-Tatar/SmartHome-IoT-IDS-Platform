import json
import random
import time
import paho.mqtt.client as mqtt
from config import BROKER_HOST, BROKER_PORT, KEEPALIVE

MQTT_TOPIC = "smart_home/contact/data"
CLIENT_ID = "SmartContact_Sim_01"


def on_connect(client, userdata, flags, rc):
  if rc == 0:
    print(f"[{CLIENT_ID}] MQTT Broker'a bağlandı.")


def main():
  client = mqtt.Client(client_id=CLIENT_ID, callback_api_version=mqtt.CallbackAPIVersion.VERSION1)
  client.on_connect = on_connect

  try:
    client.connect(BROKER_HOST, BROKER_PORT, keepalive=KEEPALIVE)
  except Exception as e:
    print(f"[{CLIENT_ID}] HATA: {e}")
    return

  client.loop_start()

  try:
    while True:
      state = "OPEN" if random.random() > 0.85 else "CLOSED"
      battery = random.randint(90, 100)

      payload = {
          "device_id": CLIENT_ID,
          "device_type": "contact_sensor",
          "state": state,
          "battery_level_pct": battery,
          "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
      }
      client.publish(MQTT_TOPIC, json.dumps(payload))
      print(f"[{CLIENT_ID}] Gönderildi -> {payload}")
      time.sleep(8)
  except KeyboardInterrupt:
    pass
  finally:
    client.loop_stop()
    client.disconnect()


if __name__ == "__main__":
  main()