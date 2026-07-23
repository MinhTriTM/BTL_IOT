# 📖 HƯỚNG DẪN SỬ DỤNG VÀ NẠP CODE (USER & DEPLOYMENT GUIDE)
## HỆ THỐNG IOT GIÁM SÁT NHÀ NẤM VÂN CHI ĐỎ

---

### 📥 1. CHUẨN BỊ MÔI TRƯỜNG PHẦN MỀM

1. **Tải và cài đặt Arduino IDE** (phiên bản 2.x hoặc Arduino CLI).
2. **Thêm URL Quản lý Bo mạch (Additional Boards Manager URLs)** trong Arduino IDE Preferences:
   ```text
   https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
   https://arduino.esp8266.com/stable/package_esp8266com_index.json
   ```
3. **Cài đặt các Thư viện cần thiết (Library Manager)**:
   - `Blynk` (by Volodymyr Shymanskyy)
   - `BH1750` (by Christopher Laws)
   - `DHT sensor library` (by Adafruit)
   - `Adafruit Unified Sensor` (by Adafruit)

---

### ⚡ 2. HƯỚNG DẪN NẠP CODE (FIRMWARE UPLOAD)

#### **Nạp Code Cho ESP32-S3-DevKitC-1 (Cổng COM15)**
1. Kết nối dây cáp USB Type-C vào cổng **COM/UART** của ESP32-S3.
2. Mở file [esp32_s3_blynk_firebase.ino](file:///D:/IOT_NDNAM/esp32_s3_blynk_firebase/esp32_s3_blynk_firebase.ino).
3. Chọn cấu hình bo mạch:
   - **Board**: `ESP32S3 Dev Module`
   - **USB CDC On Boot**: `Enabled`
   - **PSRAM**: `OPI PSRAM`
4. Thay đổi SSID và Password Wi-Fi nhà bạn tại dòng 215.
5. Chọn cổng `COM15` và bấm **Upload**.

#### **Nạp Code Cho ESP8266 CH340 (Cổng COM12)**
1. Kết nối cáp Micro-USB vào ESP8266.
2. Mở file [ESP8266MCU_CH340.ino](file:///D:/IOT_NDNAM/ESP8266MCU_CH340/ESP8266MCU_CH340.ino).
3. Chọn bo mạch: **NodeMCU 1.0 (ESP-12E Module)**.
4. Chọn cổng `COM12` và bấm **Upload**.

---

### 📱 3. HƯỚNG DẪN SỬ DỤNG WEB DASHBOARD & MOBILE APP

1. **Truy cập Web Dashboard**:
   - Mở tệp [index.html](file:///D:/IOT_NDNAM/index.html) trực tiếp trên Google Chrome / Edge.
   - Hoặc truy cập đường dẫn Firebase Hosting đã deploy.

2. **Cài đặt thành App Di Động (PWA)**:
   - **Trên iPhone (Safari)**: Nhấn nút Share -> Chọn **"Thêm vào Màn hình chính" (Add to Home Screen)**.
   - **Trên Android (Chrome)**: Nhấn menu 3 chấm -> Chọn **"Cài đặt ứng dụng" (Install App)**.

3. **Thao tác Điều khiển 5 Đèn LED & Chế độ**:
   - Gạt công tắc **"Chế Độ Tự Động (Auto Mode)"** sang Tắt nếu muốn tự tay điều khiển từng bóng LED.
   - Nhấn trực tiếp vào nút bấm tương ứng với LED 1 (Xanh dương), LED 2 (Đỏ), LED 3 (Trắng), LED 4 (Vàng), LED 5 (Xanh lá) để bật/tắt thủ công.
