# 🔬 PHÂN TÍCH HỆ THỐNG (SYSTEM ANALYSIS & ARCHITECTURE)
## HỆ THỐNG IOT GIÁM SÁT VI KHÍ HẬU NHÀ NẤM VÂN CHI ĐỎ

---

### 📐 1. KIẾN TRÚC TỔNG QUAN (SYSTEM ARCHITECTURE)

Hệ thống được thiết kế theo mô hình **Multi-Node Hierarchical IoT Architecture** bao gồm 4 tầng cốt lõi:

```text
+-----------------------------------------------------------------------+
|                         TẦNG 4: USER INTERFACE                        |
|   - Firebase Web Dashboard (Desktop View)                             |
|   - Progressive Web App (PWA Mobile Native Experience)                |
+-----------------------------------------------------------------------+
                                   ▲
                                   │ HTTPS REST / WebSockets / Paho MQTT
                                   ▼
+-----------------------------------------------------------------------+
|                          TẦNG 3: CLOUD SERVICES                       |
|   - Firebase Realtime Database (rtdb.asia-southeast1.firebasedatabase)|
|   - Blynk IoT Cloud 2.0 (sgp1.blynk.cloud)                            |
+-----------------------------------------------------------------------+
                                   ▲
                                   │ Wi-Fi 802.11 b/g/n (2.4 GHz)
                                   ▼
+-----------------------------------------------------------------------+
|                    TẦNG 2: EDGE COMPUTING & DIAGNOSTICS               |
|   - Master Node : ESP32-S3-DevKitC-1 N8R2 (Dual Core 240MHz)           |
|     + Neopixel RGB Diagnostics (GPIO 48)                              |
|   - Backup Node : ESP8266 NodeMCU CH340 (Captive Portal AP)           |
+-----------------------------------------------------------------------+
                                   ▲
                                   │ GPIO Digital / Analog ADC / I2C Bus
                                   ▼
+-----------------------------------------------------------------------+
|                         TẦNG 1: HARDWARE SENSORS                      |
|   - DHT11 (GPIO 4)      : Nhiệt độ & Độ ẩm                           |
|   - MQ-135 (GPIO 5 ADC) : Nồng độ CO2 / Air Quality                   |
|   - BH1750 (GPIO 8/9)   : Cường độ sáng (Lux I2C)                     |
|   - 5-LED Actuator Console (GPIO 15, 16, 17, 18, 19)                  |
+-----------------------------------------------------------------------+
```

---

### 🔄 2. LUỒNG XỬ LÝ DỮ LIỆU (DATA FLOW & LOGIC)

1. **Luồng Thu Thập & Chẩn Đoán (Hardware Sensing & Self-Check)**:
   - ESP32-S3 đọc dữ liệu cảm biến định kỳ mỗi 3.0 giây.
   - Hàm `readSensorsWithDiagnostics()` kiểm tra tính hợp lệ của từng tín hiệu:
     - Nếu `DHT11` trả về giá trị `NaN` -> Cờ `dhtOk = false`.
     - Nếu `BH1750` không phản hồi trên Bus I2C địa chỉ `0x23` -> Cờ `bh1750Ok = false`.
     - Nếu `MQ-135` điện áp nằm ngoài khoảng `100 - 4000` -> Cờ `mq135Ok = false`.

2. **Luồng Chẩn Đoán Đèn LED RGB (Neopixel Pattern Trigger)**:
   - Hàm `triggerDiagnosticCode()` phát chuỗi nhấp nháy Đỏ đếm số lần tương ứng:
     - 4 Nháy Đỏ -> Thiếu/Lỗi DHT11.
     - 5 Nháy Đỏ -> Thiếu/Lỗi BH1750.
     - 6 Nháy Đỏ -> Thiếu/Lỗi MQ-135.
     - 8 Nháy Xanh Ngọc Bích -> **TẤT CẢ OK 100%**.

3. **Luồng Truyền Đồng Bộ Lên Cloud**:
   - Gói JSON gồm 13 trường dữ liệu được đẩy lên Firebase Realtime Database qua HTTP PUT request an toàn (`WiFiClientSecure.setInsecure()`).
   - Đồng thời đẩy các Virtual Pins V0 - V10 lên Blynk Cloud.

4. **Luồng Điều Khiển Phản Hồi (Closed-Loop Control)**:
   - **Auto Mode (`auto_mode == 1`)**: ESP32-S3 tự động tính toán ngưỡng tối ưu nhà nấm và kích hoạt 5 bóng LED tương ứng.
   - **Manual Mode (`auto_mode == 0`)**: Người dùng gạt công tắc trên Web/App -> Lệnh truyền về Firebase/Blynk -> ESP32-S3 bật/tắt chính xác bóng LED theo yêu cầu.
