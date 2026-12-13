# 📚 TÀI LIỆU QUY ĐỊNH CHỨC NĂNG, PHÂN QUYỀN ROLE, CẤU HÌNH CONFIG & THUẬT TOÁN HỆ THỐNG IOT

---

## 📌 1. CHỨC NĂNG CẦN THIẾT CỦA HỆ THỐNG (CORE FUNCTIONALITIES)

Hệ thống **BTL_IOT — Trạm Quan Trắc & Tự Chẩn Đoán Vi Khí Hậu Nhà Nấm Vân Chi Đỏ** bao gồm 8 nhóm chức năng cốt lõi:

### 1.1 Quan Trắc Vi Khí Hậu Thời Gian Thực (Real-Time Sensing)
- **Nhiệt độ không khí (°C)**: Đo qua cảm biến DHT11 (GPIO 4), dải đo 0°C - 50°C (Độ chính xác ±1°C).
- **Độ ẩm tương đối (%RH)**: Đo qua DHT11 (GPIO 4), dải đo 20% - 90%RH (Độ chính xác ±4%).
- **Nồng độ khí CO2 / Air Quality (ppm)**: Đo qua MQ-135 ADC (GPIO 5), dải đo 400 ppm - 2000 ppm.
- **Cường độ ánh sáng (Lux)**: Đo qua BH1750 I2C (GPIO 8/9), dải đo 1 Lux - 65,535 Lux.

### 1.2 Tự Động Hóa Chấp Hành (Closed-Loop Actuation)
- **5-LED Actuator Console**:
  - **LED 1 Blue (GPIO 15)**: Cảnh báo Độ ẩm < 80% / Kích hoạt máy phun sương.
  - **LED 2 Red (GPIO 16)**: Cảnh báo CO2 > 1000 ppm / Phát hiện khí độc.
  - **LED 3 White (GPIO 17)**: Bật đèn chiếu sáng quang hợp khi Ánh sáng < 400 Lux.
  - **LED 4 Yellow (GPIO 18)**: Cảnh báo Nhiệt độ > 31.0°C / Bật quạt quạt mát.
  - **LED 5 Green (GPIO 19)**: Đèn báo Môi trường AN TOÀN (Safe OK).
- **Động cơ Servo Cửa Gió (GPIO 14)**:
  - Tự động quay góc **90° (Mở Cửa Gió)** khi CO2 > 1000 ppm hoặc Nhiệt độ > 31.0°C.
  - Tự động quay về góc **0° (Đóng Cửa Nhà Nấm)** khi vi khí hậu trở lại an toàn.

### 1.3 Tự Chẩn Đoán Sự Cố Ngầm qua LED Neopixel RGB (GPIO 48)
- Tự động phát hiện lỗi phần cứng tại chỗ và nhấp nháy **8 Mã Màu Lỗi Red Blink**:
  - 1 nháy Đỏ: Lỗi Wi-Fi.
  - 2 nháy Đỏ: Lỗi Firebase.
  - 3 nháy Đỏ: Lỗi Blynk Cloud.
  - 4 nháy Đỏ: Lỗi/Thiếu cảm biến DHT11.
  - 5 nháy Đỏ: Lỗi/Thiếu cảm biến BH1750.
  - 6 nháy Đỏ: Lỗi/Thiếu cảm biến MQ-135.
  - 7 nháy Đỏ: Lỗi Nguồn / Ngắn mạch VCC-GND.
  - 8 nháy Xanh Ngọc: Check All Success (Đủ 100% linh kiện & Cloud OK).

### 1.4 Cơ Chế Quản Lý Wi-Fi 2 Tầng Thông Minh
- **Tầng 1**: Multi-WiFi Auto-Failover với danh sách 18 AP đã lưu sẵn.
- **Tầng 2**: Captive Portal Web Configurator AP `Mushroom_IoT_Config` (Pass `CHANGE_ME_WIFI_PASSWORD`), tự nổi trang đổi Wi-Fi khi di chuyển vị trí mới.

### 1.5 Web Dashboard Cyber-Glassmorphism & PWA Mobile App
- Giao diện HSL Dark Mode mượt mà.
- Slider điều khiển góc quay Servo 0° - 180°.
- Bảng chẩn đoán phần cứng thời gian thực (Hardware Status Card).
- Chế độ Kiosk Fullscreen Mode & Xuất Báo Cáo PDF tự động.

---

## 👥 2. DANH MỤC CÁC ROLE & CÁC CHỨC NĂNG THEO TỪNG ROLE (USER ROLES & PERMISSIONS)

Hệ thống phân chia thành 4 Role chính với các quyền truy cập và chức năng riêng biệt:

```text
+-----------------------------------------------------------------------------------+
|                                 DANH MỤC CÁC ROLE                                 |
+--------------------------+--------------------------+-----------------------------+
| ROLE 1: SUPER ADMIN      | ROLE 2: OPERATOR         | ROLE 3: VIEWER / FARM OWNER |
| (Quản Trị Viên Hệ Thống) | (Kỹ Thuật Viên Vận Hành)| (Chủ Trang Trại / Khách Xem)|
+--------------------------+--------------------------+-----------------------------+
| ROLE 4: EDGE HARDWARE CONTROLLER (Vi Điều Khiển ESP32-S3 & ESP8266)              |
+-----------------------------------------------------------------------------------+
```

### 2.1 Role 1: Super Admin (Quản Trị Viên Hệ Thống)
- **Đối tượng**: Kỹ sư IoT, Chuyên gia kĩ thuật hệ thống.
- **Chức năng độc quyền**:
  1. Cấu hình lại các ngưỡng kích hoạt tự động (Threshold Settings: Temp, Hum, CO2, Light).
  2. Quản lý danh sách Wi-Fi SSID / Passwords và Reset bộ nhớ EEPROM / NVS của vi điều khiển.
  3. Cấu hình các tham số Firebase API Key, Blynk Auth Token, MQTT Host & Port.
  4. Chuyển đổi linh hoạt giữa chế độ Auto Control và Manual Control.
  5. Xem nhật ký kỹ thuật chi tiết (Technical System Logs & Diagnostic Trace).

### 2.2 Role 2: Operator (Kỹ Thuật Viên Vận Hành)
- **Đối tượng**: Nhân viên quản lý nhà nấm, Kỹ thuật viên trực ca.
- **Chức năng**:
  1. Bật/Tắt thủ công từng bóng LED trong 5-LED Console.
  2. Kéo Slider chỉnh góc quay Động cơ Servo Cửa Gió (0° - 180°).
  3. Xuất file Báo cáo PDF kết xuất vi khí hậu theo từng thời điểm.
  4. Xem biểu đồ biến thiên 24h (Chart.js) để đánh giá xu hướng môi trường.

### 2.3 Role 3: Viewer / Farm Owner (Chủ Trang Trại / Khách Xem)
- **Đối tượng**: Chủ trang trại nấm, Khách tham quan, Người quản lý kinh doanh.
- **Chức năng (Read-Only)**:
  1. Xem thời gian thực 4 chỉ số môi trường (Nhiệt độ, Độ ẩm, CO2, Ánh sáng).
  2. Nhận thông báo đẩy PWA (Push Notification) khi môi trường vượt ngưỡng nguy hiểm.
  3. Mở ứng dụng dạng Mobile Native App trên màn hình chính điện thoại iOS / Android.

### 2.4 Role 4: Edge Hardware Controller (Bo Vi Điều Khiển ESP32-S3 / ESP8266)
- **Đối tượng**: Chip xử lý phần cứng biên.
- **Chức năng**:
  1. Thu thập dữ liệu cảm biến tần số 3000ms/lần.
  2. Tự tính toán thuật toán điều khiển khép kín (Closed-loop Logic) tại chỗ ngay cả khi mất mạng Internet.
  3. Chạy thuật toán tự chẩn đoán sự cố ngầm và phát mã màu LED Neopixel RGB.
  4. Đóng gói dữ liệu dạng JSON và stream lên Firebase HTTPS REST PUT & Blynk Cloud.

---

## ⚙️ 3. CÁC CONFIG & SETTING CÓ THỂ ĐIỀU CHỈNH (CONFIGURATIONS & SETTINGS)

Dưới đây là danh mục tất cả các tham số có thể điều chỉnh trong hệ thống:

| Tên Cấu Hình / Setting | Giá Trị Mặc Định | Khoảng Cho Phép | Mục Đích Sử Dụng | Thay Đổi Ở Đâu? |
| :--- | :---: | :---: | :--- | :--- |
| **TEMP_HIGH_THRESHOLD** | 31.0 °C | 20.0°C - 45.0°C | Ngưỡng bật LED 4 Vàng & Mở Servo Cửa Gió | Firmware / Firebase Config |
| **HUM_LOW_THRESHOLD** | 80.0 %RH | 50.0% - 95.0%RH | Ngưỡng bật LED 1 Xanh Dương (Phun Sương) | Firmware / Firebase Config |
| **CO2_HIGH_THRESHOLD** | 1000 ppm | 500 - 3000 ppm | Ngưỡng bật LED 2 Đỏ & Mở Servo Cửa Gió | Firmware / Firebase Config |
| **LIGHT_LOW_THRESHOLD**| 400 Lux | 100 - 2000 Lux | Ngưỡng bật LED 3 Trắng (Chiếu sáng) | Firmware / Firebase Config |
| **SERVO_OPEN_ANGLE** | 90° | 45° - 180° | Góc mở cửa gió thông thoáng | Firmware / Web Slider |
| **SERVO_CLOSE_ANGLE** | 0° | 0° - 30° | Góc đóng kín cửa nhà nấm | Firmware / Web Slider |
| **STREAM_INTERVAL** | 3000 ms | 1000ms - 60000ms| Chu kỳ gửi dữ liệu lên Cloud | Firmware `timer.setInterval` |
| **TX_POWER** | 19.5 dBm | 8.0 - 19.5 dBm | Công suất phát Wi-Fi cực đại | Firmware `WiFi.setTxPower` |
| **CAPTIVE_AP_NAME** | `Mushroom_IoT_Config`| Chuỗi Text | Tên Wi-Fi phát ra khi đổi vị trí | Firmware `WiFiManager` |
| **CAPTIVE_AP_PASS** | `CHANGE_ME_WIFI_PASSWORD` | >= 8 ký tự | Mật khẩu Wi-Fi AP cấu hình | Firmware `WiFiManager` |

---

## 📡 4. DANH MỤC CÁC API CÓ THỂ DÙNG (API SCHEMA & ENDPOINTS)

### 4.1 Firebase Realtime Database REST API

#### **Endpoint Cập Nhật Dữ Liệu Realtime (PUT / PATCH)**:
- **URL**: `HTTPS PUT https://mushroomdiseasedetection-default-rtdb.asia-southeast1.firebasedatabase.app/sensor_data.json`
- **Payload Request (JSON)**:
  ```json
  {
    "temperature": 27.2,
    "humidity": 86.5,
    "co2": 680,
    "light": 620,
    "servo_angle": 90,
    "dht_ok": 1,
    "bh1750_ok": 1,
    "mq135_ok": 1,
    "led1_blue": 0,
    "led2_red": 0,
    "led3_white": 1,
    "led4_yellow": 0,
    "led5_green": 1,
    "auto_mode": 1,
    "timestamp": 1784809393831
  }
  ```

#### **Endpoint Đọc Dữ Liệu Thời Gian Thực (GET)**:
- **URL**: `HTTPS GET https://mushroomdiseasedetection-default-rtdb.asia-southeast1.firebasedatabase.app/sensor_data.json`

---

### 4.2 Blynk Cloud 2.0 API & Virtual Pins Mapping

| Virtual Pin | Kiểu Dữ Liệu | Quyền Han | Chức Năng Chi Tiết |
| :---: | :---: | :---: | :--- |
| **V0** | Float | Read-Only | Đọc Nhiệt độ không khí (°C) |
| **V1** | Float | Read-Only | Đọc Độ ẩm tương đối (%RH) |
| **V2** | Integer | Read-Only | Đọc Cường độ ánh sáng (Lux) |
| **V3** | Integer | Read-Only | Đọc Nồng độ khí CO2 (ppm) |
| **V5** | Integer (0/1) | Read / Write | Bật/Tắt LED 1 Xanh Dương (Ẩm) |
| **V6** | Integer (0/1) | Read / Write | Bật/Tắt LED 2 Đỏ (Cảnh báo CO2) |
| **V7** | Integer (0/1) | Read / Write | Bật/Tắt LED 3 Trắng (Chiếu sáng) |
| **V8** | Integer (0/1) | Read / Write | Bật/Tắt LED 4 Vàng (Cảnh báo Nhiệt) |
| **V9** | Integer (0/1) | Read / Write | Bật/Tắt LED 5 Xanh Lá (Safe OK) |
| **V10** | Integer (0/1) | Read / Write | Chuyển đổi Auto Mode (1) / Manual Mode (0) |
| **V11** | Integer (0-180)| Read / Write | Điều chỉnh góc quay Động cơ Servo (Cửa Gió) |

---

## 🧮 5. CÁC LOGIC VÀ THUẬT TOÁN CỐT LÕI (LOGICS & ALGORITHMS)

### 5.1 Thuật Toán Chẩn Đoán Sự Cố & Nhấp Nháy Neopixel RGB
```text
  [BẮT ĐẦU VÒNG ĐỌC CẢM BIẾN]
              │
              ▼
   (Kiểm tra Wi-Fi OK?) ──[NO]──► Nhấp nháy 🔴 1 Nháy Đỏ
              │[YES]
              ▼
 (Kiểm tra Firebase OK?) ──[NO]──► Nhấp nháy 🔴 2 Nháy Đỏ
              │[YES]
              ▼
   (Kiểm tra DHT11 OK?) ──[NO]──► Nhấp nháy 🔴 4 Nháy Đỏ
              │[YES]
              ▼
  (Kiểm tra BH1750 OK?) ──[NO]──► Nhấp nháy 🔴 5 Nháy Đỏ
              │[YES]
              ▼
   (Kiểm tra MQ-135 OK?) ──[NO]──► Nhấp nháy 🔴 6 Nháy Đỏ
              │[YES]
              ▼
  [TẤT CẢ PHẦN CỨNG OK] ─────────► Nhấp nháy ❇️ 8 Nháy Xanh Ngọc
```

---

### 5.2 Thuật Toán Điều Khiển Vòng Kín Closed-Loop Control
1. Đọc tín hiệu 4 cảm biến Nhiệt độ ($T$), Độ ẩm ($H$), CO2 ($C$), Ánh sáng ($L$).
2. Nếu `auto_mode == 1`:
   - $LED_1 = (H < 80.0)$
   - $LED_2 = (C > 1000)$
   - $LED_3 = (L < 400)$
   - $LED_4 = (T > 31.0)$
   - $LED_5 = (\neg LED_2 \land \neg LED_4)$
   - $ServoAngle = (LED_2 \lor LED_4) ? 90^\circ : 0^\circ$

---

### 5.3 Thuật Toán Multi-WiFi Auto-Failover
1. Khởi tạo danh sách 18 AP đã biết.
2. Thử kết nối ưu tiên mạng active `Hau 1`.
3. Nếu thất bại sau 10 giây ➔ Kích hoạt `wifiMulti.run()` quét tự động 18 mạng.
4. Nếu cả 18 mạng thất bại ➔ Mở Web Captive Portal phát AP `Mushroom_IoT_Config` tại IP `192.168.4.1`.

---

<div align="center">
  <b>Bản quyền tài liệu thuộc về Dự án BTL_IOT — Nguyễn Đình Nam</b><br>
  <i>Đã đồng bộ 100% lên GitHub Repository: https://github.com/MinhTriTM/BTL_IOT</i>
</div>
