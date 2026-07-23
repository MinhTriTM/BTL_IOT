# ⚙️ TÀI LIỆU THÔNG SỐ KỸ THUẬT & LED DIAGNOSTICS (HARDWARE SPECS)
## HỆ THỐNG IOT GIÁM SÁT NHÀ NẤM VÂN CHI ĐỎ

---

### 🔌 1. BẢNG SƠ ĐỒ ĐẤU NỐI CHI TIẾT (COMPLETE PINOUT TABLE)

| Tên Linh Kiện | Chuẩn Giao Tiếp | Chân Linh Kiện | Điện Trở Hạn Dòng | Chân ESP32-S3 | Điện Áp Hoạt Động | Chức Năng Chi Tiết |
| :--- | :--- | :--- | :---: | :--- | :---: | :--- |
| **DHT11** | Digital 1-Wire | DATA | — | **GPIO 4** | 3.3V / 5V | Đo Nhiệt độ (0-50°C) & Độ ẩm (20-90%RH) |
| **BH1750** | I2C Bus | SDA / SCL | — | **GPIO 8 / 9** | 3.3V | Đo Cường độ sáng (1 - 65535 Lux) |
| **MQ-135** | Analog ADC | A0 | Mạch chia áp | **GPIO 5 (ADC)** | 5V VCC / 3.3V Logic | Đo CO2 & Chất lượng không khí (10-1000ppm) |
| **LED 1 (Blue)** | Digital Output | Anode (+) | 220Ω | **GPIO 15** | 3.3V | Cảnh báo độ ẩm thấp / Kích hoạt phun sương |
| **LED 2 (Red)** | Digital Output | Anode (+) | 220Ω | **GPIO 16** | 3.3V | Cảnh báo nồng độ khí Gas/CO2 nguy hiểm |
| **LED 3 (White)**| Digital Output | Anode (+) | 220Ω | **GPIO 17** | 3.3V | Chiếu sáng bổ sung nhà nấm |
| **LED 4 (Yellow)**| Digital Output | Anode (+) | 220Ω | **GPIO 18** | 3.3V | Cảnh báo nhiệt độ cao |
| **LED 5 (Green)**| Digital Output | Anode (+) | 220Ω | **GPIO 19** | 3.3V | Báo trạng thái môi trường An Toàn (Safe OK) |
| **Neopixel RGB** | Addressable LED | DIN | Tích hợp bo | **GPIO 48** | 3.3V | Phát mã màu & Nhấp nháy chẩn đoán sự cố |

---

### 🚨 2. BẢNG MÃ CHẨN ĐOÁN LED DIAGNOSTIC CODES

Đèn **LED Neopixel RGB (GPIO 48)** dán sẵn trên mạch ESP32-S3 phát mã chẩn đoán dựa trên sự kết hợp giữa **Màu Sắc (RGB Color)** và **Số Lần Nhấp Nháy (Blink Pattern Counts)**:

#### **Mã Màu Trạng Thái Kết Nối**
- 🟡 **VÀNG FLASH (Yellow Blink 3 lần)**: Hệ thống đang khởi động / Quét thiết bị.
- 🟦 **XANH DƯƠNG (Blue Solid)**: Đã kết nối thành công Wi-Fi & Firebase REST API.
- 🟣 **TÍM (Purple Solid)**: Đã kết nối thành công MQTT / Blynk Cloud.
- 🟢 **XANH LÁ (Green Breathe)**: Hệ thống hoạt động bình thường (System OK).

#### **Mã Báo Lỗi Nhấp Nháy Màu Đỏ (Red Blink Error Codes)**
- 🔴 **1 Nháy Đỏ**: Lỗi kết nối Wi-Fi (Chưa cấp được IP).
- 🔴 **2 Nháy Đỏ**: Lỗi kết nối Server Firebase HTTPS.
- 🔴 **3 Nháy Đỏ**: Lỗi kết nối Blynk Cloud / MQTT Host.
- 🔴 **4 Nháy Đỏ**: **THIẾU / CẮM SAI DÂY DHT11** (Chân GPIO 4).
- 🔴 **5 Nháy Đỏ**: **THIẾU / CẮM SAI DÂY BH1750** (Chân SDA 8, SCL 9 I2C).
- 🔴 **6 Nháy Đỏ**: **THIẾU / CẮM SAI DÂY MQ-135** (Chân ADC GPIO 5).
- 🔴 **7 Nháy Đỏ**: **LỖI NGUỒN / CẮM NGƯỢC CỰC VCC - GND**.

#### **Mã Báo Kiểm Tra Đầy Đủ Thành Công**
- ❇️ **8 NHÁY XANH NGỌC BÍCH (Cyan 8-Blink)**: **CHECK ALL SUCCESS** — Đã cắm đầy đủ 100% 3 cảm biến, 5 đèn LED và kết nối Cloud hoàn hảo!
