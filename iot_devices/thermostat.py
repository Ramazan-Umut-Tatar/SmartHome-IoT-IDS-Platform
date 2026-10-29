import json
import random
import time
import paho.mqtt.client as mqtt
from config import BROKER_HOST, BROKER_PORT, KEEPALIVE

MQTT_TOPIC = "smart_home/living_room/thermostat"  # Topic kurala uygun hale getirildi
CLIENT_ID = "Thermostat_Sim_01"


def on_connect(client, userdata, flags, rc):
  if rc == 0:
    print(f"[{CLIENT_ID}] MQTT Broker'a bağlandı.")


def main():
  client = mqtt.Client(
    client_id=CLIENT_ID, callback_api_version=mqtt.CallbackAPIVersion.VERSION1
  )
  client.on_connect = on_connect

  try:
    client.connect(BROKER_HOST, BROKER_PORT, keepalive=KEEPALIVE)
  except Exception as e:
    print(f"[{CLIENT_ID}] HATA: {e}")
    return

  client.loop_start()

  try:
    while True:
      current_temp = round(random.uniform(18.0, 28.0), 1)
      target_temp = 22.0
      mode = random.choice(["HEATING", "COOLING", "OFF"])

      payload = {
          "device_id": CLIENT_ID,
          "device_type": "thermostat",
          "temperature": current_temp,  # 'current_temp_c' yerine kuralın bekledigi 'temperature' yapildi
          "target_temp_c": target_temp,
          "mode": mode,
          "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
      }
      client.publish(MQTT_TOPIC, json.dumps(payload))
      print(f"[{CLIENT_ID}] Gönderildi -> {payload}")
      time.sleep(6)
  except KeyboardInterrupt:
    pass
  finally:
    client.loop_stop()
    client.disconnect()


if __name__ == "__main__":
  main()