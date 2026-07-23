# Truy vấn Q77: Khắc phục triệt để độ trễ video YUY2 (3s - 8s / frame)

## Câu hỏi của người dùng
"đã nhận camera và hiển thị tuy nhiên do esp chịu không nổi nên bị delay, 3s đến 8s/ 1 frame"

## Suy nghĩ (Thinking) của Agent
- **Phân tích nguyên nhân gây trễ**:
  1. **WiFi Power Save Mode (Mặc định)**: ESP-IDF mặc định bật chế độ tiết kiệm năng lượng cho module WiFi (`WIFI_PS_MIN_MODEM`). Chế độ này đưa module WiFi vào trạng thái ngủ định kỳ, gây ra độ trễ (latency) truyền nhận gói tin TCP/HTTP rất cao (có thể lên tới vài giây). Đối với việc truyền tải frame dữ liệu YUY2 thô (38KB), Power Save làm tốc độ truyền bị kéo dài đáng kể.
  2. **Trễ do nghẽn hàng đợi (Queue Lag)**: Trong `frame_handling_task`, ta đang ngủ 1 giây sau khi xử lý mỗi frame (`vTaskDelay(pdMS_TO_TICKS(1000))`). Vì camera liên tục sản xuất 10 frame/giây nhưng ta chỉ tiêu thụ 1 frame/giây, hàng đợi `frame_queue` luôn bị đầy các frame cũ. Sự chậm trễ tiêu thụ này cộng thêm trễ mạng tạo ra hiện tượng trễ tích lũy (Buffer lag).
- **Giải pháp tối ưu**:
  1. **Tắt WiFi Power Save**: Thêm dòng `esp_wifi_set_ps(WIFI_PS_NONE);` trong hàm `wifi_init_sta` để ép WiFi chạy ở hiệu năng cao nhất, giảm ping xuống dưới 10ms.
  2. **Bỏ ngủ 1s ở Server**: Vì ta đã bỏ phần nén JPEG (Server chỉ copy byte thô YUY2 siêu nhanh), ta không cần ngủ 1 giây ở Server nữa. Hãy để Server tiêu thụ frame ở tốc độ tối đa của camera (10 FPS) và liên tục ghi đè frame mới nhất vào global buffer. Client (Javascript) sẽ chủ động quyết định tốc độ fetch (ví dụ: 1 FPS hoặc 5 FPS tùy ý). Như vậy dữ liệu gửi đi luôn là frame thời gian thực mới nhất, loại bỏ hoàn toàn trễ tích lũy.

## Giải pháp thực hiện
- Sửa đổi [main.cpp](file:///D:/IOT_NDNAM/esp32_camera_yolo/main/main.cpp):
  - Thêm `esp_wifi_set_ps(WIFI_PS_NONE);` vào `wifi_init_sta`.
  - Thay thế `vTaskDelay(pdMS_TO_TICKS(1000))` bằng `vTaskDelay(pdMS_TO_TICKS(10))` trong `frame_handling_task`.
- Biên dịch và nạp lại code.
