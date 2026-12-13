import os
import requests
import json
import time

print("==================================================")
print("=== KIỂM THỬ TOÀN BỘ HỆ THỐNG MUSHROOM IOT ===")
print("==================================================")

BLYNK_TOKEN = os.environ.get("BLYNK_TOKEN", "")
if not BLYNK_TOKEN:
    raise SystemExit("BLYNK_TOKEN chua duoc dat trong bien moi truong")
FIREBASE_URL = "https://mushroomdiseasedetection-default-rtdb.asia-southeast1.firebasedatabase.app"
FIREBASE_AUTH = "AIzaSyAIrfFI1BfvXG7HkzQXYfwR5OJTqJkWpTo"

# 1. TEST BLYNK API
print("\n[TEST 1] Kiểm tra Blynk Cloud REST API...")
blynk_url = f"https://sgp1.blynk.cloud/external/api/isHardwareConnected?token={BLYNK_TOKEN}"
try:
    r = requests.get(blynk_url, timeout=5)
    if r.status_code == 200:
        print(f"  -> Blynk API Response: SUCCESS (Status 200)")
        print(f"  -> Hardware Connection Status: {r.text.strip()}")
    else:
        print(f"  -> Blynk API Response Lỗi: HTTP {r.status_code}")
except Exception as e:
    print(f"  -> Lỗi kết nối Blynk: {e}")

# 2. TEST FIREBASE REALTIME DATABASE READ
print("\n[TEST 2] Kiểm tra đọc dữ liệu từ Firebase Realtime Database...")
fb_read_url = f"{FIREBASE_URL}/sensor_data.json?auth={FIREBASE_AUTH}"
try:
    r = requests.get(fb_read_url, timeout=5)
    if r.status_code == 200:
        print(f"  -> Firebase Read Response: SUCCESS (Status 200)")
        print(f"  -> Dữ liệu hiện tại trên Firebase: {json.dumps(r.json(), indent=2)}")
    else:
        print(f"  -> Firebase Read Lỗi: HTTP {r.status_code} - {r.text}")
except Exception as e:
    print(f"  -> Lỗi kết nối Firebase Read: {e}")

# 3. TEST FIREBASE REALTIME DATABASE WRITE (Gửi dữ liệu kiểm thử giả lập)
print("\n[TEST 3] Kiểm tra ghi dữ liệu giả lập lên Firebase Realtime Database...")
test_payload = {
    "temperature": 27.2,
    "humidity": 87.5,
    "light": 635.0,
    "co2": 710.0,
    "soil_moisture": 82.0,
    "wifi_status": True,
    "blynk_status": True,
    "devices": {
        "air_conditioner": True,
        "fan": True,
        "mist": True,
        "light": True
    },
    "timestamp": int(time.time() * 1000)
}
fb_write_url = f"{FIREBASE_URL}/sensor_data.json?auth={FIREBASE_AUTH}"
try:
    r = requests.put(fb_write_url, data=json.dumps(test_payload), timeout=5)
    if r.status_code == 200:
        print(f"  -> Firebase Write Response: SUCCESS (Status 200)")
        print(f"  -> Đã đẩy thành công dữ liệu Test lên Firebase Realtime Database!")
    else:
        print(f"  -> Firebase Write Lỗi: HTTP {r.status_code} - {r.text}")
except Exception as e:
    print(f"  -> Lỗi kết nối Firebase Write: {e}")

print("\n==================================================")
print("=== ĐÃ HOÀN THÀNH KIỂM THỬ TOÀN BỘ HỆ THỐNG ===")
print("==================================================")
