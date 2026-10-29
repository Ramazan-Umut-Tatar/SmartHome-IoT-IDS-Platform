import json
import random
import time
import paho.mqtt.client as mqtt
from config import BROKER_HOST, BROKER_PORT, KEEPALIVE

MQTT_TOPIC = "smart_home/vacuum/data"
CLIENT_ID = "SmartVacuum_Sim_01"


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
  statuses = ["DOCKED", "CLEANING", "CHARGING", "RETURNING"]

  try:
    while True:
      status = random.choice(statuses)
      battery = random.randint(20, 100)
      bin_full = random.choice([True, False]) if status == "CLEANING" else False

      payload = {
          "device_id": CLIENT_ID,
          "device_type": "robot_vacuum",
          "status": status,
          "battery_level_pct": battery,
          "dust_bin_full": bin_full,
          "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
      }
      client.publish(MQTT_TOPIC, json.dumps(payload))
      print(f"[{CLIENT_ID}] Gönderildi -> {payload}")
      time.sleep(15)
  except KeyboardInterrupt:
    pass
  finally:
    client.loop_stop()
    client.disconnect()


if __name__ == "__main__":
  main()