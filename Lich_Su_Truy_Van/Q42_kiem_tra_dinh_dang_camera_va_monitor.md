# Truy vấn Q42: Kiểm tra định dạng thực tế được Camera hỗ trợ qua Monitor

## Câu hỏi của người dùng
Người dùng phản hồi rằng sau khi nạp code, Dashboard vẫn báo:
- Thông số Camera: `640x480@15FPS (Format: MJPEG)`.
- Số Frame đã nhận: `0`.
- Log sự kiện mới nhất: bị kẹt ở `Webcam connected. Opening stream...`.
- Luồng video `/stream` vẫn trả về `503 Service Unavailable`.

## Suy nghĩ (Thinking) của Agent
- **Phân tích hiện tượng**:
  - Việc log sự kiện bị kẹt ở `Webcam connected. Opening stream...` có nghĩa là hàm `uvc_host_stream_open` được gọi nhưng chưa bao giờ trả về thành công để log `Streaming live video...`.
  - Có hai khả năng xảy ra:
    1. Hàm `uvc_host_stream_open` bị treo bên trong driver USB Host của ESP-IDF do vấn đề cấu hình endpoint hoặc bộ nhớ.
    2. Độ phân giải `320x240 MJPEG` không được webcam Genius FaceCam 1000X hỗ trợ (camera có thể chỉ hỗ trợ `320x240 YUY2` chứ không hỗ trợ `320x240 MJPEG`, hoặc chỉ hỗ trợ `640x480 MJPEG` và `1280x720 MJPEG`). Khi ta yêu cầu độ phân giải không được hỗ trợ, driver UVC tìm kiếm không ra format tương thích và báo lỗi, hoặc bị kẹt trong quá trình thương lượng thông số (UVC Probe and Commit).
- **Giải pháp**:
  - Chạy công cụ PlatformIO Device Monitor để đọc toàn bộ log khởi động và danh sách định dạng được camera in ra (dưới tag `CAM_FORMAT`).
  - Dựa trên danh sách định dạng thực tế đó, ta sẽ chọn đúng cấu hình độ phân giải và định dạng (MJPEG/YUY2) mà camera hỗ trợ để cấu hình lại `vs_format` cho stream.

## Giải pháp thực hiện
- Chạy lệnh `pio device monitor -b 115200 -p COM13` dưới dạng task nền.
- Đợi 8 giây để thu thập logs, sau đó dừng task monitor và đọc log để tìm các dòng chứa `CAM_FORMAT` hoặc `UVC`.
