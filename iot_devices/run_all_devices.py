import subprocess
import sys
import time

# iot_devices klasörü altında bulunan aktif cihaz scriptlerimizin listesi
# iot_devices klasörü altında bulunan aktif cihaz scriptlerimizin listesi (Yolları eklendi)
DEVICE_SCRIPTS = [
    "iot_devices/smart_fan.py",
    "iot_devices/smart_light.py",
    "iot_devices/smart_lock.py",
    "iot_devices/thermostat.py",
    "iot_devices/smart_motion_sensor.py",
    "iot_devices/smart_smoke_detector.py",
    "iot_devices/smart_energy_meter.py",
    "iot_devices/smart_garage_door.py",
    "iot_devices/smart_blinds.py",
    "iot_devices/smart_contact_sensor.py",
    "iot_devices/smart_water_leak.py",
    "iot_devices/smart_robot_vacuum.py",
    "iot_devices/smart_gas_leak.py",
    "iot_devices/smart_air_purifier.py",
    "iot_devices/smart_irrigation.py",
]



def main():
  processes = []
  print("🏠 [MASTER RUNNER] Tüm akıllı ev cihazları simülasyonu başlatılıyor...")

  try:
    # Her bir cihaz scriptini ayrı bir süreç (process) olarak başlat
    for script in DEVICE_SCRIPTS:
      print(f"[*] Başlatılıyor: {script}")
      p = subprocess.Popen([sys.executable, script])
      processes.append(p)
      # Cihazların broker'ı aynı anda boğmaması için küçük bir gecikme
      time.sleep(0.3)

    print(
        "\n✅ [MASTER RUNNER] Tüm cihazlar aktif ve veri akışı başladı! (Durdurmak"
        " için CTRL+C basınız)\n"
    )

    # Süreçlerin çalışmaya devam etmesini sağla
    while True:
      time.sleep(1)

  except KeyboardInterrupt:
    print(
        "\n🛑 [MASTER RUNNER] Durdurma sinyali alındı, tüm cihazlar"
        " kapatılıyor..."
    )
    # Çalışan tüm alt süreçleri sonlandır
    for p in processes:
      p.terminate()
      p.wait()
    print("👋 [MASTER RUNNER] Tüm cihaz simülasyonları güvenle kapatıldı.")


if __name__ == "__main__":
  main()