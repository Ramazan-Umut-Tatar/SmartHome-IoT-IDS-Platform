import json
import random
import time
import paho.mqtt.client as mqtt

BROKER_HOST = "127.0.0.1"
BROKER_PORT = 1883
MQTT_TOPIC = "smart_home/air_purifier/data"
CLIENT_ID = "SmartAirPurifier_Sim_01"


#Akıllı Hava Temizleyici
#İç mekan hava kalitesi indeksini (AQI), filtre ömrünü ve çalışma modunu bildirir.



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

  filter_life = 84.0  # Başlangıç filtre ömrü yüzdesi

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

      payload_json = json.dumps(payload)
      client.publish(MQTT_TOPIC, payload_json)
      print(f"[{CLIENT_ID}] Veri Gönderildi -> {payload_json}")

      time.sleep(11)
  except KeyboardInterrupt:
    print(f"\n[{CLIENT_ID}] Durduruluyor...")
  finally:
    client.loop_stop()
    client.disconnect()


if __name__ == "__main__":
  main()