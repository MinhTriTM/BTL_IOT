# Truy vấn Q76: Phân tích định dạng YUY2 của camera mới và cấu hình tương thích

## Câu hỏi của người dùng
Người dùng phản hồi log Dashboard và Agent đã bắt được log monitor của camera mới `"swc 02 webcam"`.

## Suy nghĩ (Thinking) của Agent
- **Phân tích log nhận diện camera mới**:
  - Dòng log: `CAM_FORMAT: Index: 0, Width: 160, Height: 120, Format type: 2, Default Interval: 1000000`
  - Camera này chỉ có duy nhất 1 định dạng phần cứng là `160x120 @ 10 FPS` với `Format type = 2` (tương ứng với **YUY2 / Uncompressed**).
  - Do camera không hỗ trợ nén MJPEG, driver UVC bắt buộc phải được cấu hình chạy ở định dạng YUY2.

- **Vấn đề luồng Stream HTTP**:
  - Trình duyệt không thể render trực tiếp dữ liệu YUY2 nhô ra từ luồng stream HTTP MJPEG thông thường.
  - **Giải pháp tối ưu nhất**:
    1. Cấu hình driver UVC trên ESP32-S3 hoạt động ở định dạng `160x120@10FPS YUY2`.
    2. Thay đổi API `/stream` (mở luồng stream liên tục) thành API `/frame` (trả về 1 frame ảnh YUY2 nhị phân thô, kích thước `160 * 120 * 2 = 38400` bytes).
    3. Trên Dashboard HTML/JS: Thay thế thẻ `<img>` bằng thẻ `<canvas id="video-canvas" width="160" height="120">`.
    4. Sử dụng Javascript trên trình duyệt để gọi fetch `/frame` tuần tự (1 giây 1 lần để giữ 1 FPS), nhận về ArrayBuffer chứa dữ liệu YUY2, sau đó chạy thuật toán giải mã YUY2 sang RGBA bằng Javascript và vẽ trực tiếp lên canvas.
    5. Giải pháp này giúp ESP32-S3 hoạt động cực kỳ nhẹ nhàng (không cần mã hóa JPEG phần mềm rất nặng) và ổn định.

## Câu trả lời cuối cùng
Xác nhận cấu hình YUY2 và giải pháp giải mã phía Client. Sửa đổi [main.cpp](file:///D:/IOT_NDNAM/esp32_camera_yolo/main/main.cpp) để chuyển cấu hình sang `160x120@10FPS (YUY2)`, thay thế luồng `/stream` bằng `/frame` và cập nhật Javascript trên Dashboard để tự giải mã YUY2 sang RGBA vẽ lên thẻ canvas.
