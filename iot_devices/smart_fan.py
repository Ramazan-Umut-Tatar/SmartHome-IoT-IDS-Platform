import json
import random
import time
import paho.mqtt.client as mqtt

# --- MQTT ve Cihaz Konfigürasyonu ---
BROKER_HOST = "127.0.0.1"
BROKER_PORT = 1883
MQTT_TOPIC = "smart_home/fan/data"
CLIENT_ID = "SmartFan_Sim_01"


def on_connect(client, userdata, flags, rc):
  """MQTT Broker'a bağlanıldığında tetiklenen callback fonksiyonu"""
  if rc == 0:
    print(f"[{CLIENT_ID}] MQTT Broker'a başarıyla bağlandı!")
  else:
    print(f"[{CLIENT_ID}] Bağlantı başarısız oldu, hata kodu: {rc}")


def main():
  # MQTT Client nesnesini oluştur
  client = mqtt.Client(client_id=CLIENT_ID, callback_api_version=mqtt.CallbackAPIVersion.VERSION1)
  client.on_connect = on_connect

  # Bağlantı denemesi (Hata yönetimi ile)
  try:
    print(
        f"[{CLIENT_ID}] {BROKER_HOST}:{BROKER_PORT} adresindeki MQTT"
        " Broker'a bağlanılıyor..."
    )
    client.connect(BROKER_HOST, BROKER_PORT, keepalive=60)
  except Exception as e:
    print(
        f"[{CLIENT_ID}] KRİTİK HATA: Broker'a bağlanılamadı! Detay: {e}"
    )
    print(
        "Lütfen Docker üzerinden Mosquitto broker'ın çalıştığından emin olun"
        " (docker compose up -d)."
    )
    return

  # Arka planda MQTT ağ döngüsünü başlat
  client.loop_start()

  try:
    print(f"[{CLIENT_ID}] Veri simülasyonu başlatıldı. Çıkış için CTRL+C basınız.")
    while True:
      # Akıllı fan çalışma parametrelerini simüle et
      status = random.choice(["ON", "OFF"])
      speed_level = random.randint(1, 3) if status == "ON" else 0
      motor_temp = round(random.uniform(25.0, 45.0), 1) if status == "ON" else 22.5

      # Gönderilecek JSON veri paketi
      payload_data = {
          "device_id": CLIENT_ID,
          "device_type": "smart_fan",
          "status": status,
          "speed_level": speed_level,
          "motor_temp_c": motor_temp,
          "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
      }

      # Sözlüğü JSON formatına çevir
      payload_json = json.dumps(payload_data)

      # Veriyi MQTT topic üzerine yayınla (publish)
      client.publish(MQTT_TOPIC, payload_json)
      print(f"[{CLIENT_ID}] Veri Gönderildi -> {MQTT_TOPIC} | {payload_json}")

      # 5 saniye bekle
      time.sleep(5)

  except KeyboardInterrupt:
    print(f"\n[{CLIENT_ID}] Kullanıcı tarafından durduruldu. Çıkılıyor...")
  finally:
    # Bağlantıları güvenli bir şekilde kapat
    client.loop_stop()
    client.disconnect()
    print(f"[{CLIENT_ID}] Bağlantı sonlandırıldı.")


if __name__ == "__main__":
  main()