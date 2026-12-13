import requests
import time
import sqlite3
import os

# ==================== CẤU HÌNH HỆ THỐNG ====================
# Thay thế bằng mã Auth Token thực tế từ App Blynk của bạn
BLYNK_TOKEN = os.environ.get("BLYNK_TOKEN", "")
if not BLYNK_TOKEN:
    raise SystemExit("BLYNK_TOKEN chua duoc dat trong bien moi truong") 
# Địa chỉ server Blynk khu vực Châu Á Thái Bình Dương (SGP)
BLYNK_API_URL = "https://sgp1.blynk.cloud/external/api/get"

# Cấu hình Virtual Pins tương ứng trên Blynk của nhà nấm
PINS = {
    "temperature": "V0",      # Nhiệt độ không khí
    "humidity": "V1",         # Độ ẩm không khí
    "soil_moisture": "V2"     # Độ ẩm phôi nấm (nếu có)
}

# Tần suất kéo dữ liệu (ví dụ: 300 giây = 5 phút một lần)
PULL_INTERVAL_SECONDS = 300 

# Đường dẫn file Cơ sở dữ liệu SQLite cục bộ trên Jetson Nano
DB_PATH = "mushroom_farm_data.db"
# ==========================================================

def init_database():
    """Khởi tạo SQLite Database cục bộ để lưu trữ lịch sử cảm biến"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sensor_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            temperature REAL,
            humidity REAL,
            soil_moisture REAL
        )
    """)
    conn.commit()
    conn.close()
    print(f"[DATABASE] Đã khởi tạo cơ sở dữ liệu thành công tại: {os.path.abspath(DB_PATH)}")

def pull_data_from_blynk():
    """Gửi HTTP request kéo dữ liệu từ các chân Virtual Pins của Blynk Cloud"""
    params = {
        "token": BLYNK_TOKEN,
        PINS["temperature"]: "",
        PINS["humidity"]: "",
        PINS["soil_moisture"]: ""
    }
    
    try:
        # Gọi Blynk HTTP REST API
        response = requests.get(BLYNK_API_URL, params=params, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            # Blynk trả về dạng dict chứa giá trị của các Pin
            temp = float(data.get(PINS["temperature"], 0.0))
            hum = float(data.get(PINS["humidity"], 0.0))
            soil = float(data.get(PINS["soil_moisture"], 0.0))
            
            print(f"[BLYNK] Lấy dữ liệu thành công: Nhiệt độ={temp}°C, Độ ẩm={hum}%, Độ ẩm phôi={soil}%")
            return temp, hum, soil
        else:
            print(f"[LỖI BLYNK] API trả về mã lỗi: {response.status_code} - {response.text}")
            
    except requests.exceptions.RequestException as e:
        print(f"[LỖI KẾT NỐI] Không thể kết nối tới Blynk Cloud: {e}")
    except ValueError as e:
        print(f"[LỖI XỬ LÝ] Lỗi chuyển đổi kiểu dữ liệu số: {e}")
        
    return None

def save_to_database(temp, hum, soil):
    """Lưu dữ liệu cảm biến vào database cục bộ kèm timestamp"""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO sensor_history (temperature, humidity, soil_moisture)
            VALUES (?, ?, ?)
        """, (temp, hum, soil))
        conn.commit()
        conn.close()
        print("[DATABASE] Đã ghi nhận dữ liệu cảm biến mới vào SQLite.")
    except sqlite3.Error as e:
        print(f"[LỖI DATABASE] Không thể ghi dữ liệu: {e}")

def main():
    print("=== CHƯƠNG TRÌNH KÉO DỮ LIỆU TỰ ĐỘNG TỪ BLYNK VỀ JETSON NANO ===")
    init_database()
    
    while True:
        start_time = time.time()
        print(f"\n[HỆ THỐNG] Bắt đầu chu kỳ lấy mẫu lúc: {time.strftime('%Y-%m-%d %H:%M:%S')}")
        
        sensor_data = pull_data_from_blynk()
        if sensor_data:
            temp, hum, soil = sensor_data
            save_to_database(temp, hum, soil)
            
        # Tính toán thời gian ngủ để đảm bảo đúng chu kỳ
        elapsed_time = time.time() - start_time
        sleep_time = max(0, PULL_INTERVAL_SECONDS - elapsed_time)
        print(f"[HỆ THỐNG] Chờ {sleep_time:.1f} giây trước chu kỳ tiếp theo...")
        time.sleep(sleep_time)

if __name__ == "__main__":
    main()
