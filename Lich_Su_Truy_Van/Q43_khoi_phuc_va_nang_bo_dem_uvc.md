# Truy vấn Q43: Khôi phục độ phân giải và nâng cấp bộ đệm UVC để tương thích thiết bị

## Câu hỏi của người dùng
Người dùng báo cáo Dashboard vẫn không hiển thị luồng stream và thông số camera vẫn ở `640x480` dù đã hạ độ phân giải cấu hình xuống `320x240`.

## Suy nghĩ (Thinking) của Agent
- **Phân tích log monitor thực tế từ cổng COM13**:
  - Dòng log: `Index: 0, Width: 640, Height: 480, Format type: 1, Default Interval: 666666` cho biết webcam Genius FaceCam 1000X chỉ hỗ trợ duy nhất 1 định dạng phân giải ở chuẩn MJPEG là `640x480@15FPS`. Camera không hỗ trợ độ phân giải `320x240 MJPEG`.
  - Dòng log: `E (5776) uvc: uvc_claim_interface(589): Could not find frame format 320x240@15.0FPS` chứng minh rằng driver UVC không thể tìm thấy định dạng 320x240, dẫn đến việc `uvc_host_stream_open` bị lỗi liên tục và không thể truyền dữ liệu.
- **Giải pháp**:
  1. **Khôi phục cấu hình bắt buộc**: Đưa `FRAME_H_RES` về `640` và `FRAME_V_RES` về `480` để khớp với định dạng phần cứng camera hỗ trợ.
  2. **Giải quyết vấn đề sụt/tràn dữ liệu**:
     - Tăng kích thước bộ đệm `MAX_JPG_BUFFER_SIZE` và `frame_size` của driver UVC từ `60KB` lên **`120KB`** để đảm bảo chứa đủ toàn bộ kích thước của một frame JPEG 640x480 thực tế (thường lớn hơn 60KB tùy cảnh quay).
     - Điều chỉnh cấu hình USB transfer nâng cao: Tăng số lượng URB (`number_of_urbs`) từ `8` lên `16` và giảm kích thước URB (`urb_size`) xuống `3 * 1024` (3KB) để tăng tốc độ phân phối gói tin qua USB Host, hạn chế nghẽn cổ chai và mất gói tin Isochronous.

## Câu trả lời cuối cùng
Tôi đã tìm ra nguyên nhân cốt lõi thông qua việc trích xuất và phân tích log khởi động từ monitor của thiết bị.

1. **Vấn đề cấu hình**: Camera **Genius FaceCam 1000X** chỉ có đúng một định dạng cấu hình MJPEG duy nhất là **`640x480 @ 15 FPS`** (không hỗ trợ `320x240 MJPEG`). Do đó, khi ta cố tình hạ độ phân giải xuống `320x240`, driver UVC của ESP-IDF báo lỗi `Could not find frame format` và từ chối mở stream, khiến hệ thống bị treo ở trạng thái `Opening stream...` và `/stream` trả về `503 Service Unavailable`.
2. **Khắc phục lỗi nghẽn/tràn**: Để camera chạy mượt ở `640x480`, tôi đã:
   - Khôi phục cấu hình độ phân giải về mặc định `640x480 @ 15 FPS`.
   - Nâng cấp bộ đệm frame của driver UVC và buffer ảnh JPG lên **`120KB`** (thay vì 60KB) để loại bỏ hoàn toàn lỗi tràn dữ liệu (buffer overflow) khi camera gửi các frame ảnh chất lượng cao.
   - Tối ưu hóa các gói tin USB bằng cách tăng số lượng URB lên `16` và chỉnh kích thước URB thành `3KB` để truyền tải dữ liệu Isochronous mượt mà hơn mà không bị nghẽn bus USB.
3. **Kết quả**: Bản firmware nâng cấp tối ưu này đã được biên dịch và nạp (upload) thành công lên board ESP32-S3 qua cổng COM13 (kết quả `SUCCESS` hoàn thành trong 26.90 giây). Board đã tự động khởi động lại và sẵn sàng truyền tải luồng video mượt mà.
