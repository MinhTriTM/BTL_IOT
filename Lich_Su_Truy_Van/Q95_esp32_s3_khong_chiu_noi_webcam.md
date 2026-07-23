# Lịch Sử Truy Vấn - Q95: Khắc Phục Lỗi ESP32-S3 Không Chịu Nổi Webcam USB

## 1. Câu hỏi của người dùng
"ESP32-S3: không chịu nỗi web cam"

## 2. Suy nghĩ của Agent (Thinking)
- **Phân tích nguyên nhân kỹ thuật tại sao ESP32-S3 "không chịu nổi" Webcam UVC:**
  1. **Lỗi cấu hình bộ nhớ (Chưa bật PSRAM) [Quan trọng nhất]:**
     - Khi kiểm tra log biên dịch trong dự án, PlatformIO nhận diện board là bản `No PSRAM` và file `sdkconfig.defaults` thiếu chỉ thị bật SPIRAM chung (`CONFIG_SPIRAM=y`).
     - Hệ thống chạy hoàn toàn trên RAM nội (SRAM 320KB). Các buffer hình ảnh YUY2 (`160x120x2 = 38.4KB`), buffer RGB (`160x120x3 = 57.6KB`), buffer JPEG nén (`120KB`) và buffer driver UVC (2 frame x 120KB = 240KB) cộng lại vượt quá dung lượng SRAM nội, gây crash sập nguồn hoặc reset liên tục ngay khi khởi động.
  2. **Quá tải CPU do nén JPEG bằng phần mềm:**
     - Webcam USB Genius Facecam 1000X xuất luồng dữ liệu màu thô **YUY2**. ESP32-S3 phải giải mã YUY2 -> RGB, rồi chạy thuật toán nén `TooJpeg` bằng phần mềm (CPU). Thao tác này ngốn gần 100% CPU của chip ở xung nhịp 240MHz, tỏa nhiệt lớn và đẩy dòng điện tiêu thụ lên mức tối đa.
  3. **Sụt áp vật lý trên cổng USB OTG:**
     - Bản thân Webcam tiêu thụ dòng điện lớn (300-500mA). Trên bo mạch YD-ESP32-S3, nguồn cấp cho cổng OTG đi qua một diode bảo vệ gây sụt áp khoảng 0.4V - 0.7V. Khi chip chạy 100% CPU (do nén JPEG phần mềm) + Webcam ăn dòng lớn, điện áp cấp cho Webcam bị sụt dưới 4.5V làm chập chờn cổng USB hoặc reset chip (Brownout reset).
  4. **Giới hạn băng thông USB Full Speed (12 Mbps):**
     - Bộ điều khiển USB của ESP32-S3 chỉ hỗ trợ 12 Mbps. Với luồng YUY2 thô, băng thông này chỉ đủ gánh độ phân giải cực thấp `160x120` @ 10 FPS. Nếu cấu hình cao hơn sẽ mất gói dữ liệu và sập luồng.
- **Hành động xử lý:**
  - Cập nhật [platformio.ini](file:///D:/IOT_NDNAM/esp32_camera_yolo/platformio.ini) để bổ sung các cờ build PSRAM.
  - Cập nhật [sdkconfig.defaults](file:///D:/IOT_NDNAM/esp32_camera_yolo/sdkconfig.defaults) để kích hoạt hoàn toàn bộ nhớ PSRAM ở mức SDKConfig (`CONFIG_SPIRAM=y`, `CONFIG_SPIRAM_BOOT_INIT=y`, `CONFIG_SPIRAM_USE_MALLOC=y`).
  - Xóa file `sdkconfig` cũ để buộc PlatformIO gộp lại cấu hình mới từ `sdkconfig.defaults`.
  - Đề xuất các giải pháp khắc phục ngắn hạn (Webcam MJPEG, đấu nguồn trực tiếp) và giải pháp dài hạn (Chuyển sang module camera chuyên dụng DVP OV2640/OV5640 nén JPEG cứng phần cứng).

## 3. Câu trả lời của Agent
Xem chi tiết câu trả lời khắc phục lỗi ESP32-S3 quá tải Webcam tại đây:
- Cấu hình PlatformIO đã sửa đổi: [platformio.ini](file:///D:/IOT_NDNAM/esp32_camera_yolo/platformio.ini)
- Cấu hình SDKConfig defaults đã sửa đổi: [sdkconfig.defaults](file:///D:/IOT_NDNAM/esp32_camera_yolo/sdkconfig.defaults)
