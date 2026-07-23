# Truy vấn Q49: Khôi phục cấu hình URB tương thích và khắc phục lỗi "Enqueue URB error"

## Câu hỏi của người dùng
Người dùng phản hồi Dashboard vẫn báo số frame bằng 0 và log sự kiện hiển thị `Streaming live video...` nhưng video không chạy.

## Suy nghĩ (Thinking) của Agent
- **Phân tích log monitor serial**:
  - Dòng log: `E (12686) USB HOST: Enqueue URB error: ESP_ERR_INVALID_STATE` xuất hiện liên tục ngay sau khi stream bắt đầu.
  - Lỗi này xuất hiện ngay sau khi ta thay đổi cấu hình URB sang `.number_of_urbs = 16` và `.urb_size = 3 * 1024` (3KB).
  - ESP-IDF USB Host driver từ chối submit các URB này vì cấu hình không khớp hoặc không hợp lệ đối với Isochronous endpoint có Max Packet Size là 512 bytes của camera này, hoặc do lỗi bộ nhớ DMA khi cấp phát 16 transfers.
  - Trước đây, khi sử dụng `.number_of_urbs = 8` và `.urb_size = 5 * 1024` (5KB), hệ thống hoàn toàn tương thích và không gặp lỗi `Enqueue URB error: ESP_ERR_INVALID_STATE`.
- **Giải pháp**:
  - Khôi phục cấu hình URB về mức tương thích ổn định:
    - `.number_of_urbs = 8`
    - `.urb_size = 5 * 1024` (5KB)
  - Giữ nguyên các thông số tối ưu khác đã chứng minh hiệu quả:
    - Băng thông đệm frame `frame_size = 120 * 1024` (120KB) và `MAX_JPG_BUFFER_SIZE = 120 * 1024` (120KB) để tránh lỗi tràn bộ đệm.
    - Giới hạn 1 FPS bằng phần mềm nhờ delay `1000ms`.

## Giải pháp thực hiện
- Sử dụng `replace_file_content` để chỉnh sửa cấu hình `advanced` trong [main.cpp](file:///D:/IOT_NDNAM/esp32_camera_yolo/main/main.cpp).
- Tiến hành biên dịch và nạp lại firmware.
