# Truy vấn Q89: Điều chỉnh tốc độ kéo frame của Client đạt mức 3 FPS (333ms)

## Câu hỏi của người dùng
"thành 3fps"

## Suy nghĩ (Thinking) của Agent
- Người dùng muốn giới hạn tốc độ hiển thị video thực tế trên Dashboard ổn định ở mức **3 FPS** (tránh kéo quá nhanh gây quá tải băng thông mạng trường học).
- Để cấu hình đạt đúng 3 FPS:
  - Thời gian chờ giữa các lần fetch (polling interval) của client Javascript cần được thiết lập là `1000ms / 3 ≈ 333ms`.
  - Agent sẽ sửa đổi hàm `fetchFrame` trong `dashboard_html` tại tệp [main.cpp](file:///D:/IOT_NDNAM/esp32_camera_yolo/main/main.cpp), chuyển các lệnh `setTimeout(fetchFrame, 100)` thành `setTimeout(fetchFrame, 333)`.
- Tiến hành nạp code mới xuống board qua cổng `COM13`.

## Giải pháp thực hiện
- Sửa đổi `main.cpp` thông qua `replace_file_content`.
- Tiến hành nạp code.
