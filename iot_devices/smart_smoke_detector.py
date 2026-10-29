import json
import random
import time
import paho.mqtt.client as mqtt
from config import BROKER_HOST, BROKER_PORT, KEEPALIVE

MQTT_TOPIC = "smart_home/smoke/data"
CLIENT_ID = "SmartSmoke_Sim_01"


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
      roll = random.random()
      if roll > 0.98:
        alarm = "DANGER"
        smoke = round(random.uniform(4.5, 9.9), 2)
      elif roll > 0.90:
        alarm = "WARNING"
        smoke = round(random.uniform(1.5, 4.4), 2)
      else:
        alarm = "NORMAL"
        smoke = round(random.uniform(0.0, 0.3), 2)

      payload = {
          "device_id": CLIENT_ID,
          "device_type": "smoke_detector",
          "alarm_status": alarm,
          "smoke_density_ppm": smoke,
          "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
      }
      client.publish(MQTT_TOPIC, json.dumps(payload))
      print(f"[{CLIENT_ID}] Gönderildi -> {payload}")
      time.sleep(7)
  except KeyboardInterrupt:
    pass
  finally:
    client.loop_stop()
    client.disconnect()


if __name__ == "__main__":
  main()