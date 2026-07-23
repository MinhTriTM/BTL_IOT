# Truy vấn Q46: Khôi phục cấu hình FPS phần cứng và giới hạn 1 FPS ở tầng phần mềm

## Câu hỏi của người dùng
Người dùng phản hồi Dashboard vẫn báo số frame bằng 0 và log sự kiện bị kẹt ở `Webcam connected. Opening stream...`.

## Suy nghĩ (Thinking) của Agent
- **Phân tích nguyên nhân**:
  - Tương tự như độ phân giải, camera Genius FaceCam 1000X chỉ hỗ trợ tần số quét cố định ở mức phần cứng là `15 FPS` (khoảng cách frame mặc định `666666` tức 15 FPS).
  - Khi đặt `FRAME_FPS = 1` trong cấu hình driver, hàm `uvc_host_stream_open` tìm kiếm định dạng `640x480@1.0FPS` nhưng không thấy định dạng nào như vậy trên camera, dẫn tới việc tiếp tục trả về lỗi `Could not find frame format` và thất bại trong việc mở stream. Điều này lý giải tại sao hệ thống bị kẹt ở bước mở stream.
- **Giải pháp**:
  - **Khôi phục FPS phần cứng**: Đặt `FRAME_FPS` về lại `15` trong cấu hình driver để driver UVC thương lượng thành công và mở stream với camera.
  - **Giới hạn 1 FPS ở tầng phần mềm**:
    - Giữ nguyên `vTaskDelay(pdMS_TO_TICKS(1000))` trong `frame_handling_task` để ESP32 chỉ đọc và copy 1 frame mỗi giây từ queue. Các frame còn lại sẽ tự động bị hàng đợi (queue size = 2) từ chối và driver sẽ tự động giải phóng ở callback, giúp tiết kiệm tối đa tài nguyên CPU và dòng điện.
    - Giữ nguyên trì hoãn gửi HTTP stream ở mức `1000ms` (1 FPS) để tiết kiệm băng thông truyền tải WiFi.
  - **Cải thiện chuẩn đoán lỗi trên Dashboard**: Cập nhật biến `last_uvc_log` khi `uvc_host_stream_open` thất bại để hiển thị mã lỗi trực quan trên Dashboard cho người dùng dễ theo dõi.

## Câu trả lời cuối cùng
Tôi đã phân tích vấn đề và thực hiện giải pháp khắc phục triệt để như sau:
1. **Nguyên nhân chính**: Việc thay đổi `FRAME_FPS` thành `1` trực tiếp trong cấu hình phần cứng của driver khiến driver UVC của ESP-IDF tìm kiếm định dạng `640x480@1.0FPS`. Vì camera Genius FaceCam 1000X chỉ hỗ trợ duy nhất mức `15 FPS` ở phần cứng nên driver báo lỗi `Could not find frame format` và từ chối mở stream, khiến hệ thống tiếp tục bị kẹt ở trạng thái `Opening stream...` và `/stream` trả về `503 Service Unavailable`.
2. **Giải pháp thực hiện**: 
   - Khôi phục `FRAME_FPS` về lại **`15`** để UVC driver thương lượng phần cứng thành công và mở được stream.
   - Vẫn giữ nguyên giới hạn xử lý **1 FPS bằng phần mềm** nhờ lệnh trì hoãn `vTaskDelay(pdMS_TO_TICKS(1000))` trong `frame_handling_task` và `stream_handler`. Tốc độ này giúp tiết kiệm tải CPU, tiết kiệm băng thông WiFi và giảm dòng tiêu thụ của USB.
   - Bổ sung ghi log lỗi cụ thể vào biến `last_uvc_log` khi hàm `uvc_host_stream_open` thất bại để tránh tình trạng im lặng khi có lỗi.
3. **Nạp firmware**: Firmware mới đã được biên dịch và nạp (upload) thành công lên board ESP32-S3 qua cổng COM13 (kết quả `SUCCESS` hoàn tất trong 27.19 giây). Board đã tự động khởi động lại và hiện tại đang chạy ở chế độ tối ưu này.
