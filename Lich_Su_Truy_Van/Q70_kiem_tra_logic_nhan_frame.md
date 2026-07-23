# Truy vấn Q70: Phân tích nguyên nhân số frame nhận được bằng 0 khi log báo Streaming

## Câu hỏi của người dùng
Người dùng gửi log Dashboard:
- Cường độ sóng: `-50 dBm` (rất tốt)
- Log sự kiện: `Streaming live video...`
- Số Frame đã nhận: `0`
- Lỗi USB truyền nhận: `0`

## Suy nghĩ (Thinking) của Agent
- **Phân tích log**:
  - `Log sự kiện mới nhất: Streaming live video...`: Log này được in ra khi hệ thống mở UVC stream thành công và đang chạy task xử lý frame.
  - Tuy nhiên, `Số Frame đã nhận: 0` có nghĩa là hàm callback nhận frame của driver UVC (`frame_cb` hoặc tương đương) chưa từng nhận được một frame hình ảnh hoàn chỉnh nào từ camera gửi lên.
  - Đồng thời `Lỗi USB truyền nhận: 0` cho thấy không có lỗi bus USB phát sinh (không có lỗi Enqueue URB hay lỗi kết nối USB CDC/Host).
- **Xem xét nguyên nhân**:
  - Có thể do trì hoãn phần mềm `vTaskDelay(pdMS_TO_TICKS(1000))` được đặt trong vòng lặp nhận frame (`frame_handling_task` hoặc `stream_cb`) khiến hàng đợi bị kẹt hoặc driver UVC bị nghẽn không thể hoàn thành gói tin MJPEG?
  - Hoặc do camera chưa thực sự cắm vào cổng Native USB (OTG) dưới? Nhưng nếu chưa cắm webcam thì log sự kiện phải báo `Waiting for webcam connection...` chứ không thể báo `Streaming live video...`. Nên chắc chắn webcam ĐÃ cắm vào cổng USB OTG và được nhận diện.
  - Để biết chính xác, Agent cần xem lại đoạn code xử lý callback nhận frame và task truyền nhận trong [main.cpp](file:///D:/IOT_NDNAM/esp32_camera_yolo/main/main.cpp).

## Giải pháp thực hiện
- Đọc nội dung tệp [main.cpp](file:///D:/IOT_NDNAM/esp32_camera_yolo/main/main.cpp) đoạn xử lý camera (khoảng từ dòng 500 đến 650).
