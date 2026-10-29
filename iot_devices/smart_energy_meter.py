import json
import random
import time
import paho.mqtt.client as mqtt
from config import BROKER_HOST, BROKER_PORT, KEEPALIVE

MQTT_TOPIC = "smart_home/energy/data"
CLIENT_ID = "SmartEnergy_Sim_01"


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
  total_kwh = 124.50

  try:
    while True:
      voltage = round(random.uniform(218.0, 232.0), 1)
      current = round(random.uniform(0.5, 8.5), 2)
      power = round(voltage * current, 1)
      total_kwh = round(total_kwh + (power / 3600000.0) * 5, 4)

      payload = {
          "device_id": CLIENT_ID,
          "device_type": "energy_meter",
          "voltage_v": voltage,
          "current_a": current,
          "power_w": power,
          "total_consumption_kwh": total_kwh,
          "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
      }
      client.publish(MQTT_TOPIC, json.dumps(payload))
      print(f"[{CLIENT_ID}] Gönderildi -> {payload}")
      time.sleep(5)
  except KeyboardInterrupt:
    pass
  finally:
    client.loop_stop()
    client.disconnect()


if __name__ == "__main__":
  main()