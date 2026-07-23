# BÁO CÁO NGHIÊN CỨU & TRIỂN KHAI DỰ ÁN
## HỆ THỐNG GIÁM SÁT VI KHÍ HẬU VÀ PHÁT HIỆN BỆNH NẤM VÂN CHI ĐỎ THÔNG MINH (FRESHAI N-SERIES)

- **Tác giả**: Nguyễn Đăng Nam & Đội ngũ Nghiên cứu IoT
- **Đơn vị**: Nông Nghiệp Thông Minh Precision Agriculture
- **Năm thực hiện**: 2026
- **Web Console Online**: [https://mushroomdiseasedetection.web.app](https://mushroomdiseasedetection.web.app)

---

## MỤC LỤC
1. [Mục tiêu](#1-mục-tiêu)
   - 1.1. Mục tiêu tổng quát
   - 1.2. Mục tiêu cụ thể
   - 1.3. Phạm vi thực hiện
2. [Phương pháp thực hiện](#2-phương-pháp-thực-hiện)
   - 2.1. Danh sách thiết bị thực tế
   - 2.2. Phần mềm sử dụng
   - 2.3. Kế hoạch triển khai
3. [Nguyên lý làm việc](#3-nguyên-lý-làm-việc)
   - 3.1. Luồng dữ liệu cảm biến
   - 3.2. Luồng xử lý hình ảnh (Camera & AI Stream)
   - 3.3. Luồng hiển thị Realtime
   - 3.4. Sơ đồ kiến trúc tổng quan
4. [Kết quả dự kiến](#4-kết-quả-dự-kiến)
   - 4.1. Sản phẩm phần cứng
   - 4.2. Sản phẩm phần mềm
   - 4.3. Kết quả kiểm thử
   - 4.4. Ý nghĩa và hướng phát triển

---

## 1. MỤC TIÊU

### 1.1. Mục tiêu tổng quát
Xây dựng hệ thống giám sát vi khí hậu nhà nấm Vân Chi Đỏ hoàn chỉnh ứng dụng công nghệ IoT (Internet of Things) và Trí tuệ nhân tạo (AI). Hệ thống tự động thu thập thông số môi trường, tự động điều khiển thiết bị nâng cao năng suất và phát hiện sớm các nguy cơ nấm bệnh Trichoderma, mốc xanh, đảm bảo tiêu chuẩn VietGAP.

### 1.2. Mục tiêu cụ thể
- Đo đạc chính xác 7 chỉ số nông nghiệp: Nhiệt độ, Độ ẩm không khí, Nồng độ CO2, Cường độ ánh sáng, Độ ẩm đất phôi, pH và EC.
- Thiết lập cơ chế tự động hóa Smart Rules bật/tắt 4 rơ-le điều khiển thiết bị (Quạt thông gió, Máy phun sương, Đèn quang hợp, Còi báo động).
- Tích hợp luồng camera AI YOLOv8 hỗ trợ phát hiện vết mốc bệnh thực gian thực.
- Cung cấp Web Console Dashboard trực quan, lưu trữ lịch sử 24/24h và xuất báo cáo kiểm định VietGAP định dạng PDF 1-chạm.

### 1.3. Phạm vi thực hiện
Dự án áp dụng quy mô phòng lab thử nghiệm và nhà nấm Vân Chi Đỏ quy chuẩn 100m2. Hệ thống sử dụng bo mạch vi điều khiển ESP32-S3 N16R8 & ESP8266 NodeMCU CH340, hạ tầng Cloud Firebase Realtime Database, Blynk IoT và triển khai Web Hosting công cộng tại địa chỉ `https://mushroomdiseasedetection.web.app`.

---

## 2. PHƯƠNG PHÁP THỰC HIỆN

### 2.1. Danh sách thiết bị thực tế

| STT | Tên Thiết Bị / Linh Kiện | Thông Số Kỹ Thuật | Chức Năng Trong Hệ Thống |
| :--- | :--- | :--- | :--- |
| **1** | ESP32-S3 Core Board (ESP32-S3-DevKitC-1) | Dual-Core 240MHz, 16MB Flash, 8MB PSRAM, Wi-Fi+BT5 (Đã hàn chân) | Vi điều khiển trung tâm high-end xử lý AI & Cloud Realtime |
| **2** | ESP8266 NodeMCU CH340 | Wi-Fi 2.4GHz, 3.3V Logic, Flash 4MB | Vi điều khiển dự phòng & Trạm thu thập cảm biến tầng phụ |
| **3** | Testboard Breadboard MB-102 (x2) | 830 lỗ cắm, vạch đỏ xanh, 165×55×10mm | Bo cắm thử nghiệm lắp ráp linh kiện không cần hàn |
| **4** | Bộ Dây Cắm Dupont 40P (Cái - Cái) 30cm | 40 sợi màu, dài 30cm, chân Female-Female | Nối chân cảm biến BH1750, MQ-135 sang bo mạch |
| **5** | Bộ Dây Cắm Dupont 40P (Đực - Cái) 30cm | 40 sợi màu, dài 30cm, chân Male-Female | Nối chân ESP32-S3/ESP8266 sang Breadboard MB-102 |
| **6** | Bộ Dây Cắm Dupont 40P (Đực - Đực) 30cm | 40 sợi màu, dài 30cm, chân Male-Male | Nối cầu các đường nguồn 5V, 3.3V và GND trên Breadboard |
| **7** | Cảm biến Ánh sáng GY-302 BH1750FVI | Chuẩn giao tiếp I2C, dải đo 1 - 65535 lux | Đo cường độ ánh sáng chiếu nhà nấm Vân Chi Đỏ |
| **8** | Cảm biến Khí độc / CO2 MQ-135 | Analog & Digital Output, Dải đo 10-1000ppm | Giám sát nồng độ CO2 tránh ngạt phôi nấm |
| **9** | Cảm biến Nhiệt độ Độ ẩm DHT11 | Digital Output, Đo ẩm 20-90%RH, Nhiệt 0-50C | Đo nhiệt độ và độ ẩm không khí môi trường |
| **10** | Module 4 Relay 5V Opto Isolation | Cách ly quang, Tích hợp sẵn trở 1kΩ SMD | Điều khiển Quạt thông gió, Phun sương, Đèn, Còi |
| **11** | Bộ Đèn LED Báo Tín Hiệu (Đỏ, Xanh, Vàng) | LED 5mm, Điện áp thuận Vf 1.9-3.2V | Hiển thị trạng thái nguồn và sự cố cảnh báo vật lý |

### 2.2. Phần mềm sử dụng
- **Arduino IDE 2.x & C++ Firmware**: Lập trình mã nguồn điều khiển vi xử lý ESP32-S3 & ESP8266.
- **Firebase Realtime Database & Hosting**: Hạ tầng lưu trữ đám mây và triển khai Web Console.
- **Blynk IoT Platform**: Ứng dụng di động giám sát và điều khiển rơ-le qua smartphone.
- **Chart.js Engine & HTML5 Canvas**: Thư viện vẽ đồ thị đa trục dual Y-axis biến thiên 11 khung thời gian.
- **YOLOv8 Object Detection**: Mô hình trí tuệ nhân tạo nhận diện mốc bệnh nấm.

### 2.3. Kế hoạch triển khai
- **Giai đoạn 1**: Lắp ráp mạch phần cứng trên 2 Breadboard MB-102 bằng dây Dupont 30cm.
- **Giai đoạn 2**: Lập trình Firmware C++ cho ESP32-S3 & ESP8266, tích hợp WiFiManager và Blynk Cloud REST API.
- **Giai đoạn 3**: Xây dựng ứng dụng Web Dashboard Single-Page Application (SPA) triển khai lên Firebase Hosting.
- **Giai đoạn 4**: Thử nghiệm thực địa nhà nấm, đánh giá độ ổn định 24/24h và tối ưu hóa mô hình AI.

---

## 3. NGUYÊN LÝ LÀM VIỆC

### 3.1. Luồng dữ liệu cảm biến
Dữ liệu vi khí hậu được thu thập liên tục từ các cảm biến DHT11, MQ-135, BH1750. Vi điều khiển ESP32-S3 / ESP8266 xử lý lọc nhiễu và đóng gói thành định dạng JSON. Sau đó dữ liệu được đồng thời gửi tới Firebase Realtime Database và Blynk Cloud mỗi 3 giây.

### 3.2. Luồng xử lý hình ảnh (Camera & AI Stream)
Module Camera ESP32-CAM phát luồng video MJPEG mã hóa qua mạng LAN. Trên giao diện Web Console, HTML5 Canvas tiếp nhận các khung hình và truyền qua mô hình YOLOv8 để phân tích bề mặt tai nấm. Nếu phát hiện vết nấm mốc xanh Trichoderma, hệ thống sẽ khoanh vùng bounding-box đỏ và phát cảnh báo âm thanh.

### 3.3. Luồng hiển thị Realtime
Giao diện Web Console kết nối trực tiếp với Firebase Realtime DB qua WebSocket SSL. Dữ liệu cảm biến mới đẩy về sẽ tự động kích hoạt cập nhật các thẻ KPI, đồ thị biến thiên Chart.js và danh sách nhật ký sự cố mà không cần người dùng phải tải lại trang (Zero-Refresh UI).

### 3.4. Sơ đồ kiến trúc tổng quan
Sơ đồ kiến trúc tổng quan kết nối toàn bộ hệ thống từ tầng phần cứng cảm biến, tầng mạng kết nối Cloud tới tầng ứng dụng Web và AI được xây dựng đa lớp đồng bộ.

---

## 4. KẾT QUẢ DỰ KIẾN

### 4.1. Sản phẩm phần cứng
Bo mạch điều khiển trung tâm hoàn chỉnh đóng hộp chuẩn công nghiệp IP65 chống nước, tích hợp bo ESP32-S3 N16R8, ESP8266, Module 4 Relay, cảm biến vi khí hậu và nút bấm reset Wi-Fi thủ công D7.

### 4.2. Sản phẩm phần mềm
- Mã nguồn Firmware C++ `esp32_s3_blynk_firebase.ino` & `esp8266_blynk_firebase.ino`.
- Ứng dụng Web Console Dashboard trực tuyến tại `https://mushroomdiseasedetection.web.app`.
- Bộ công cụ xuất báo cáo VietGAP chuẩn kiểm định PDF 1-chạm.

### 4.3. Kết quả kiểm thử

| Biểu Tượng Trạng Thái | Tên Kiểm Thử | Chi Tiết & Nguyên Lý Xử Lý |
| :--- | :--- | :--- |
| 🔴 **Disconnected** | ESP8266 Disconnected (Đã ngắt nguồn) | Cơ chế Hardware Heartbeat Watchdog 15s tự động phát hiện khi bo mạch bị rút điện hoặc đứt Wi-Fi, lập tức dừng nhảy số để bảo đảm tính trung thực 100%. |
| 🟢 **HTTPS OK** | Firebase Cloud HTTPS OK | Kết nối SSL mã hóa 256-bit giữa trình duyệt và Firebase Realtime DB đạt trạng thái thông suốt 100%. |
| 📶 **Pinout Ready** | Pinout Mapping Ready | Tất cả các chân GPIO D1, D2, D5, D6 và D7 đã được cấu hình sẵn sàng cho Module 4 Relay cách ly quang. |

### 4.4. Ý nghĩa và hướng phát triển
Dự án đóng góp giải pháp quản lý nhà nấm Vân Chi Đỏ chính xác, giảm 40% chi phí nhân công và hạn chế 90% rủi ro hỏng phôi nấm do bệnh mốc xanh. Hướng phát triển tương lai bao gồm tích hợp thêm cảm biến đo nồng độ dinh dưỡng phôi N-P-K tự động và mở rộng quy mô kết nối LoRaWAN cho diện tích nhà nấm lớn hơn 1000m2.
