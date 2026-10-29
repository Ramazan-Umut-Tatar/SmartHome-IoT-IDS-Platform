import json
import random
import time
import paho.mqtt.client as mqtt

BROKER_HOST = "127.0.0.1"
BROKER_PORT = 1883
MQTT_TOPIC = "smart_home/irrigation/data"
CLIENT_ID = "SmartIrrigation_Sim_01"


def on_connect(client, userdata, flags, rc):
  if rc == 0:
    print(f"[{CLIENT_ID}] MQTT Broker'a bağlandı.")


def main():
  client = mqtt.Client(client_id=CLIENT_ID, callback_api_version=mqtt.CallbackAPIVersion.VERSION1)
  client.on_connect = on_connect

  try:
    client.connect(BROKER_HOST, BROKER_PORT, keepalive=60)
  except Exception as e:
    print(f"[{CLIENT_ID}] HATA: Broker'a bağlanılamadı! {e}")
    return

  client.loop_start()

  try:
    while True:
      soil_moisture = round(random.uniform(25.0, 75.0), 1)
      valve_status = "OPEN" if soil_moisture < 35.0 else "CLOSED"

      payload = {
          "device_id": CLIENT_ID,
          "device_type": "irrigation_system",
          "soil_moisture_pct": soil_moisture,
          "valve_status": valve_status,
          "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
      }

      payload_json = json.dumps(payload)
      client.publish(MQTT_TOPIC, payload_json)
      print(f"[{CLIENT_ID}] Veri Gönderildi -> {payload_json}")

      time.sleep(20)
  except KeyboardInterrupt:
    print(f"\n[{CLIENT_ID}] Durduruluyor...")
  finally:
    client.loop_stop()
    client.disconnect()


if __name__ == "__main__":
  main()