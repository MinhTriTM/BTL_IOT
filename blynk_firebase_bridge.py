import requests
import time
import json
import sqlite3
import os

# ==================== CẤU HÌNH BLYNK IOT ====================
BLYNK_TOKEN = os.environ.get("BLYNK_TOKEN", "")
if not BLYNK_TOKEN:
    raise SystemExit("BLYNK_TOKEN chua duoc dat trong bien moi truong")
BLYNK_API_URL = "https://sgp1.blynk.cloud/external/api/get"

# Cấu hình Virtual Pins trên Blynk
PINS = {
    "temperature": "V0",
    "humidity": "V1",
    "light": "V2",
    "co2": "V3"
}

# ==================== CẤU HÌNH FIREBASE REALTIME DATABASE ====================
FIREBASE_DATABASE_URL = "https://mushroomdiseasedetection-default-rtdb.asia-southeast1.firebasedatabase.app"
FIREBASE_AUTH_KEY = "AIzaSyAIrfFI1BfvXG7HkzQXYfwR5OJTqJkWpTo"

PULL_INTERVAL = 5  # Chu kỳ 5 giây kéo dữ liệu 1 lần

DB_PATH = "mushroom_farm_data.db"

def init_local_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sensor_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            temperature REAL,
            humidity REAL,
            light REAL,
            co2 REAL
        )
    """)
    conn.commit()
    conn.close()

def pull_blynk_data():
    """Kéo dữ liệu cảm biến trực tiếp từ Blynk Cloud API"""
    params = {
        "token": BLYNK_TOKEN,
        PINS["temperature"]: "",
        PINS["humidity"]: "",
        PINS["light"]: "",
        PINS["co2"]: ""
    }
    
    try:
        response = requests.get(BLYNK_API_URL, params=params, timeout=5)
        if response.status_code == 200:
            data = response.json()
            temp = float(data.get(PINS["temperature"], 26.5))
            hum = float(data.get(PINS["humidity"], 88.0))
            light = float(data.get(PINS["light"], 650.0))
            co2 = float(data.get(PINS["co2"], 720.0))
            return {
                "temperature": temp,
                "humidity": hum,
                "light": light,
                "co2": co2,
                "wifi_status": True,
                "blynk_status": True,
                "timestamp": int(time.time() * 1000)
            }
        else:
            print(f"[BLYNK ERROR] HTTP {response.status_code}: {response.text}")
    except Exception as e:
        print(f"[BLYNK FETCH FAILED] {e}")
    return None

def push_to_firebase(sensor_data):
    """Đẩy dữ liệu cảm biến vừa kéo từ Blynk sang Firebase Realtime Database"""
    url = f"{FIREBASE_DATABASE_URL}/sensor_data.json?auth={FIREBASE_AUTH_KEY}"
    try:
        response = requests.put(url, data=json.dumps(sensor_data), timeout=5)
        if response.status_code == 200:
            print(f"[FIREBASE SUCCESS] Đã đồng bộ lên Firebase: Temp={sensor_data['temperature']}°C, Hum={sensor_data['humidity']}%, Light={sensor_data['light']}lux, CO2={sensor_data['co2']}ppm")
            return True
        else:
            print(f"[FIREBASE ERROR] Status: {response.status_code}, Response: {response.text}")
    except Exception as e:
        print(f"[FIREBASE PUSH FAILED] {e}")
    return False

def save_local_db(data):
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO sensor_history (temperature, humidity, light, co2)
            VALUES (?, ?, ?, ?)
        """, (data["temperature"], data["humidity"], data["light"], data["co2"]))
        conn.commit()
        conn.close()
    except Exception as e:
        print(f"[LOCAL DB ERROR] {e}")

def main():
    print("=== BLYNK TO FIREBASE REALTIME BRIDGE STARTED ===")
    init_local_db()
    
    while True:
        sensor_data = pull_blynk_data()
        if sensor_data:
            push_to_firebase(sensor_data)
            save_local_db(sensor_data)
        time.sleep(PULL_INTERVAL)

if __name__ == "__main__":
    main()
