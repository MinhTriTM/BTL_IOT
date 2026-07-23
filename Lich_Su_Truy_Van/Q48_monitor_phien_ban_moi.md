# Truy vấn Q48: Chạy Monitor Serial kiểm tra luồng video thực tế

## Câu hỏi của người dùng
Người dùng phản hồi Dashboard hiển thị:
- Log sự kiện mới nhất: `Streaming live video...`
- Số Frame đã nhận: `0`
- Uptime: `2 phút 33 giây`
- Lỗi USB: `0`

## Suy nghĩ (Thinking) của Agent
- **Phân tích trạng thái**:
  - Log `Streaming live video...` cho thấy `uvc_host_stream_open` đã thành công và `uvc_host_stream_start` đã được gọi.
  - Tuy nhiên, sau 2 phút 33 giây chạy, Số Frame vẫn bằng `0` và hệ thống không báo lỗi timeout `No frame received in 5s`.
  - Đây là một hiện tượng lạ: nếu không nhận được frame nào trong 5 giây thì đáng ra hàm `xQueueReceive` phải hết thời gian chờ (timeout) và ghi log lỗi timeout. Việc không ghi log lỗi timeout và số frame vẫn bằng 0 có thể do:
    1. Thiết bị bị treo cứng ở một lệnh nào đó (ví dụ như `xSemaphoreTake` hoặc hàm nội bộ của driver UVC).
    2. Có lỗi hệ thống (như Guru Meditation Error / Crash) xảy ra ngay sau khi gọi `uvc_host_stream_start` dẫn đến việc chip bị reset (nhưng Uptime lại báo 2 phút 33 giây, điều này loại trừ khả năng reset liên tục, trừ khi uptime được tính từ phía Client bằng cách nào đó? Không, uptime là `data.uptime` gửi từ ESP32 qua API `/status`).
    3. Trình duyệt đang hiển thị dữ liệu cũ từ cache? Hoặc API `/status` bị treo và trình duyệt không nhận được dữ liệu mới nên giữ nguyên giao diện cũ (nhưng cường độ sóng vẫn thay đổi từ -61 dBm sang -58 dBm, tức là Dashboard vẫn đang cập nhật dữ liệu liên tục từ API `/status`!).
- **Giải pháp**:
  - Chạy `pio device monitor` để xem trực tiếp log từ cổng Serial COM13. Log serial sẽ cho biết chính xác chip có bị crash không, driver UVC có báo lỗi truyền nhận Isochronous không, hoặc hàm callback có nhận được dữ liệu không.

## Giải pháp thực hiện
- Chạy lệnh `pio device monitor` dưới dạng task nền.
- Đợi 8 giây để thu thập logs và đọc log.
