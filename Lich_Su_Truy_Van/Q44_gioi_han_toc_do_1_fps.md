# Truy vấn Q44: Giới hạn tốc độ xử lý Camera xuống 1 FPS

## Câu hỏi của người dùng
Người dùng yêu cầu giới hạn tốc độ camera xuống 1 FPS ("trước tiên 1 fps").

## Suy nghĩ (Thinking) của Agent
- **Mục đích**:
  - Việc giới hạn tốc độ xử lý xuống 1 FPS (1 khung hình/giây) giúp giảm tải xử lý cực lớn cho chip ESP32-S3 (giảm tần suất sao chép bộ nhớ, giải nén và đóng gói HTTP stream).
  - Giảm đáng kể điện năng tiêu thụ và dòng tải trên cổng USB, từ đó giúp nâng cao điện áp nguồn (tránh sụt áp sâu dưới 4.12V).
  - Tiết kiệm băng thông truyền tải WiFi.
- **Giải pháp**:
  1. Cấu hình lại macro `FRAME_FPS` thành `1`.
  2. Trong hàm xử lý frame `frame_handling_task`, sau khi nhận một frame từ hàng đợi và sao chép vào bộ đệm, thêm lệnh trì hoãn `vTaskDelay(pdMS_TO_TICKS(1000))` (1 giây) trước khi tiếp tục nhận frame tiếp theo. Điều này buộc hệ thống chỉ xử lý đúng 1 frame mỗi giây, các frame dư thừa do camera gửi ở phần cứng sẽ tự động bị hàng đợi từ chối và giải phóng ở driver UVC.
  3. Trong hàm gửi luồng video `stream_handler`, thay đổi thời gian chờ giữa các lần gửi chunk hình ảnh từ `66ms` (15 FPS) thành `1000ms` (1 FPS) để đồng bộ hóa tốc độ truyền tải qua WiFi, tránh việc gửi lặp lại một bức ảnh cũ nhiều lần.

## Câu trả lời cuối cùng
Tôi đã thực hiện cấu hình giới hạn tốc độ camera và xử lý hình ảnh xuống **1 FPS** thành công:
1. **Thay đổi trong code**:
   - Cấu hình lại `FRAME_FPS` thành `1` để thương lượng với camera chạy ở tốc độ tối thiểu.
   - Thêm trì hoãn `1000ms` trong task xử lý frame để hệ thống chỉ lấy đúng 1 khung hình/giây từ driver UVC. Các frame dư thừa do phần cứng gửi liên tục sẽ tự động bị loại bỏ (drop) để tiết kiệm chu kỳ xử lý của CPU.
   - Thêm trì hoãn `1000ms` trong hàm `stream_handler` (Web Server) để luồng MJPEG phát qua WiFi đồng bộ đúng tốc độ 1 FPS, giúp giảm băng thông mạng và tải truyền tải WiFi của ESP32-S3.
2. **Nạp firmware**: Firmware mới đã được biên dịch và nạp (upload) thành công lên board ESP32-S3 qua cổng COM13 (kết quả `SUCCESS` hoàn tất trong 27.04 giây). Board đã tự động khởi động lại và hiện tại đang chạy ở chế độ 1 FPS.
