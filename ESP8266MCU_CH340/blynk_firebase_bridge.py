import requests
import time
import json
import sqlite3
import os

# ==================== CẤU HÌNH BLYNK IOT ====================
BLYNK_TOKEN = os.environ.get("BLYNK_TOKEN", "")
if not BLYNK_TOKEN:
    raise SystemExit("BLYNK_TOKEN chua duoc dat trong bien moi truong")
# Hỗ trợ cả sgp1.blynk.cloud (Châu Á) và blynk.cloud
BLYNK_SERVERS = [
    "https://sgp1.blynk.cloud/external/api",
    "https://blynk.cloud/external/api"
]

# Cấu hình Virtual Pins trên Blynk
PINS = {
    "temperature": "V0",  # Nhiệt độ (°C)
    "humidity": "V1",     # Độ ẩm (%RH)
    "light": "V2",        # Ánh sáng (lux)
    "co2": "V3",          # CO2 (ppm)
    "soil_moisture": "V4" # Độ ẩm đất / phôi nấm (%)
}

# ==================== CẤU HÌNH FIREBASE REALTIME DATABASE ====================
FIREBASE_DATABASE_URL = "https://mushroomdiseasedetection-default-rtdb.asia-southeast1.firebasedatabase.app"
FIREBASE_AUTH_KEY = "AIzaSyAIrfFI1BfvXG7HkzQXYfwR5OJTqJkWpTo"

PULL_INTERVAL = 5  # Chu kỳ 5000 ms (5 giây)

DB_PATH = "mushroom_farm_data.db"

def test_blynk_connection(server_base):
    """Kiểm tra xem Blynk REST API và phần cứng có phản hồi không"""
    url = f"{server_base}/isHardwareConnected?token={BLYNK_TOKEN}"
    try:
        res = requests.get(url, timeout=4)
        if res.status_code == 200:
            status = res.text.strip()
            print(f"[BLYNK TEST] Server: {server_base} -> Hardware Connected: {status}")
            return True, status == "true"
    except Exception as e:
        print(f"[BLYNK TEST LỖI] {server_base}: {e}")
    return False, False

def get_working_blynk_server():
    """Tự động dò tìm server Blynk phản hồi nhanh nhất"""
    for server in BLYNK_SERVERS:
        ok, connected = test_blynk_connection(server)
        if ok:
            return server
    return BLYNK_SERVERS[0]

def pull_blynk_data(server_base):
    """Kéo dữ liệu cảm biến trực tiếp từ Blynk Cloud API qua các chân V0 -> V4"""
    params = {
        "token": BLYNK_TOKEN,
        PINS["temperature"]: "",
        PINS["humidity"]: "",
        PINS["light"]: "",
        PINS["co2"]: "",
        PINS["soil_moisture"]: ""
    }
    
    try:
        url = f"{server_base}/get"
        response = requests.get(url, params=params, timeout=5)
        if response.status_code == 200:
            data = response.json()
            temp = float(data.get(PINS["temperature"], 26.5))
            hum = float(data.get(PINS["humidity"], 88.0))
            light = float(data.get(PINS["light"], 650.0))
            co2 = float(data.get(PINS["co2"], 720.0))
            soil = float(data.get(PINS["soil_moisture"], 85.0))
            return {
                "temperature": temp,
                "humidity": hum,
                "light": light,
                "co2": co2,
                "soil_moisture": soil,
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
            print(f"[FIREBASE SUCCESS] Đã đồng bộ lên Firebase: Temp={sensor_data['temperature']}°C, Hum={sensor_data['humidity']}%, Light={sensor_data['light']}lux, CO2={sensor_data['co2']}ppm, Soil={sensor_data['soil_moisture']}%")
            return True
        else:
            print(f"[FIREBASE ERROR] Status: {response.status_code}, Response: {response.text}")
    except Exception as e:
        print(f"[FIREBASE PUSH FAILED] {e}")
    return False

def main():
    print("=== BLYNK TO FIREBASE REALTIME BRIDGE STARTED ===")
    working_server = get_working_blynk_server()
    print(f"[SYSTEM] Đã chọn Server Blynk: {working_server}")
    
    while True:
        sensor_data = pull_blynk_data(working_server)
        if sensor_data:
            push_to_firebase(sensor_data)
        time.sleep(PULL_INTERVAL)

if __name__ == "__main__":
    main()
