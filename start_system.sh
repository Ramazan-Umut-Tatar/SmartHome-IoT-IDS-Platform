#!/bin/bash

# SentinelHome-IDS Otomatik Baslatma Scripti (Yeni Terminal Sekmeli Mimari)

echo "=================================================="
echo "  SENTINELHOME-IDS / OTOMATIK BASLATMA SISTEMI"
echo "=================================================="

# 1. Adim: Docker Compose ile MQTT Broker baslatilmasi
echo "[1/4] MQTT Broker (Mosquitto) baslatiliyor..."
docker compose up -d
sleep 2

# macOS terminalinde yeni sekme/pencere acmak icin AppleScript kullaniyoruz
# 2. Adim: Dashboard (Port 5001) yeni terminalde baslatiliyor
echo "[2/4] SOC Dashboard yeni terminalde aciliyor..."
osascript -e 'tell application "Terminal" to do script "cd "'$(pwd)'" && python3 dashboard/app.py"'

# 3. Adim: IDS Motoru yeni terminalde baslatiliyor
echo "[3/4] IDS Guvenlik Motoru yeni terminalde aciliyor..."
osascript -e 'tell application "Terminal" to do script "cd "'$(pwd)'" && python3 ids_engine/ids_core.py"'

# 4. Adim: Tum IoT Cihazlari yeni terminalde baslatiliyor
echo "[4/4] IoT Cihazlari yeni terminalde aciliyor (run_all_devices)..."
osascript -e 'tell application "Terminal" to do script "cd "'$(pwd)'" && python3 iot_devices/run_all_devices.py"'

echo "=================================================="
echo " Tum bilesenler ayri terminal pencerelerinde baslatildi!"
echo " Arayuz adresi: http://127.0.0.1:5001"
echo " Saldiri testi icin yeni bir terminalde calistirabilirsiniz:"
echo " python3 attack_scripts/unauthorized_command.py"
echo "=================================================="
