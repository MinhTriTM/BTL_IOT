# Q127: Tổng hợp Kiến trúc & Chiến lược Sa bàn Mô hình IoT Nhà Nấm Vân Chi Đỏ

## 1. Yêu cầu của người dùng
Tổng hợp và chuẩn hóa toàn bộ tài liệu tư vấn, thiết kế linh kiện sa bàn mô hình, sơ đồ chân GPIO (Pinout), mã nguồn firmware và kế hoạch triển khai 2 giai đoạn cho Dự án Giám sát & Phát hiện bệnh nhà nấm Vân Chi Đỏ.

## 2. Các điểm cốt lõi trong Kiến trúc Hệ thống Sa bàn:
1. **Giai đoạn 1 (Hiện tại với ESP8266 CH340 sẵn có)**:
   - Sử dụng board **NodeMCU ESP8266 CH340** đã được nạp thành công Firmware bằng Arduino CLI (`D:\IOT_NDNAM\ESP8266MCU_CH340\build_and_flash.bat`).
   - Tích hợp Đa Wi-Fi `ESP8266WiFiMulti` + Captive Portal `WiFiManager` (`Mushroom_IoT_Config`).
   - Giả lập dữ liệu sinh học 5 chỉ số (Nhiệt độ, Độ ẩm, CO₂, Ánh sáng, Độ ẩm đất) đẩy liên tục lên Blynk Cloud (`sgp1.blynk.cloud`) & Firebase Realtime DB.
   - Kết nối 100% với Web Dashboard `https://mushroomdiseasedetection.web.app/dashboard`.

2. **Giai đoạn 2 (Khi linh kiện Taobao về)**:
   - Chuyển đổi sang **ESP32-S3-N16R8** (Dual Core, 16MB Flash, 8MB PSRAM).
   - Đấu nối cảm biến thực tế: DHT11 (Nhiệt/Ẩm), BH1750 (Ánh sáng Lux I2C), MQ-135 (CO₂ Analog A0), Mắt thu hồng ngoại VS1838B / Remote IR và 4 Đèn LED đại diện 4 rơ-le (Quạt thông gió, Máy phun sương, Đèn quang hợp, Hệ thống tưới nhỏ giọt).

## 3. Kết quả
Xuất báo cáo chiến lược toàn diện cho người dùng.
