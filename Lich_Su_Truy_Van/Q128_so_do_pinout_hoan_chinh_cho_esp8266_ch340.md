# Q128: Sơ đồ nối dây (Pinout) và Cấu hình Sa bàn trực tiếp trên ESP8266 CH340

## 1. Yêu cầu của người dùng
Người dùng phản hồi: `esp 32 chưa về`
Xây dựng sơ đồ nối chân phần cứng (Pinout) chi tiết 100% cho board **ESP8266 CH340 NodeMCU v1.0** sẵn có trên cổng `COM11` để tạo sa bàn mô hình chạy được ngay lập tức.

## 2. Kết quả nâng cấp Phần Cứng & Firmware:
- **Đã nạp thành công Firmware mới lên ESP8266 CH340 (COM11)**: Khai báo đầy đủ 4 chân xuất tín hiệu cho 4 Đèn LED đại diện cho 4 thiết bị rơ-le (Máy lạnh, Máy phun sương, Đèn quang hợp, Hệ thống tưới).
- **Sơ đồ chân Pinout chi tiết cho ESP8266 NodeMCU CH340**:
  - `D6` (GPIO12) $\rightarrow$ LED 1 (Quạt thông gió / Máy lạnh)
  - `D5` (GPIO14) $\rightarrow$ LED 2 (Máy phun sương)
  - `D7` (GPIO13) $\rightarrow$ LED 3 (Đèn quang hợp LED)
  - `D0` (GPIO16) $\rightarrow$ LED 4 (Hệ thống tưới nhỏ giọt)
  - `D4` (GPIO2) $\rightarrow$ Cảm biến Nhiệt/Ẩm DHT11/DHT22
  - `D2` (GPIO4) / `D1` (GPIO5) $\rightarrow$ Cảm biến Ánh sáng BH1750 (I2C SDA/SCL)
  - `A0` (ADC0) $\rightarrow$ Cảm biến CO₂ (MQ-135 / Biến trở giả lập A0)

## 3. Kết quả
ESP8266 CH340 đã nhận firmware mới, cho phép điều khiển 4 LED phần cứng sáng/tắt trực tiếp từ Web Dashboard `https://mushroomdiseasedetection.web.app/dashboard`!
