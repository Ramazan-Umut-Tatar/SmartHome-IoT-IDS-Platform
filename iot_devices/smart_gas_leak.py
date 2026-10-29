import json
import random
import time
import paho.mqtt.client as mqtt
from config import BROKER_HOST, BROKER_PORT, KEEPALIVE

MQTT_TOPIC = "smart_home/air_purifier/data"
CLIENT_ID = "SmartAirPurifier_Sim_01"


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
  filter_life = 84.0

  try:
    while True:
      aqi = random.randint(20, 150)
      mode = random.choice(["AUTO", "SLEEP", "TURBO", "OFF"])
      filter_life = max(0.0, round(filter_life - 0.01, 2))

      payload = {
          "device_id": CLIENT_ID,
          "device_type": "air_purifier",
          "aqi_level": aqi,
          "mode": mode,
          "filter_life_pct": filter_life,
          "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
      }
      client.publish(MQTT_TOPIC, json.dumps(payload))
      print(f"[{CLIENT_ID}] Gönderildi -> {payload}")
      time.sleep(11)
  except KeyboardInterrupt:
    pass
  finally:
    client.loop_stop()
    client.disconnect()


if __name__ == "__main__":
  main()