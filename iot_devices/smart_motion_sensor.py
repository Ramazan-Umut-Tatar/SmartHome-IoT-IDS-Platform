import json
import random
import time
import paho.mqtt.client as mqtt

BROKER_HOST = "127.0.0.1"
BROKER_PORT = 1883
MQTT_TOPIC = "smart_home/motion/data"
CLIENT_ID = "SmartMotion_Sim_01"


#Akıllı Hareket ve Varlık Sensörü
#Odada hareket algılama durumunu, pil seviyesini ve sinyal kalitesini bildirir.


def on_connect(client, userdata, flags, rc):
  if rc == 0:
    print(f"[{CLIENT_ID}] MQTT Broker'a bağlandı.")
  else:
    print(f"[{CLIENT_ID}] Bağlantı başarısız, kod: {rc}")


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
      motion_detected = random.choice([True, False])
      battery_level = random.randint(85, 100)
      signal_dbm = random.randint(-70, -40)

      payload = {
          "device_id": CLIENT_ID,
          "device_type": "motion_sensor",
          "motion_detected": motion_detected,
          "battery_level_pct": battery_level,
          "signal_strength_dbm": signal_dbm,
          "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
      }

      payload_json = json.dumps(payload)
      client.publish(MQTT_TOPIC, payload_json)
      print(f"[{CLIENT_ID}] Veri Gönderildi -> {payload_json}")

      time.sleep(6)
  except KeyboardInterrupt:
    print(f"\n[{CLIENT_ID}] Durduruluyor...")
  finally:
    client.loop_stop()
    client.disconnect()


if __name__ == "__main__":
  main()