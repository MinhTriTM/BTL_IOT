# Truy vấn Q57: Kiểm tra kết nối cổng COM và nạp cấu hình WiFi DThU STAFF

## Câu hỏi của người dùng
"ip naof"

## Suy nghĩ (Thinking) của Agent
- Người dùng muốn biết địa chỉ IP của thiết bị để truy cập Dashboard.
- Tuy nhiên, trước đó lệnh nạp firmware cấu hình WiFi `"DThU STAFF"` bị lỗi do mất kết nối cổng COM (board chưa cắm vào máy tính). Do đó thiết bị vẫn đang chạy firmware WiFi `"Hau 1"`.
- Agent cần quét lại danh sách cổng COM bằng `pio device list`.
  - Nếu đã có cổng COM của ESP32-S3: Tiến hành chạy nạp code ngay lập tức để thiết bị kết nối vào mạng WiFi trường `"DThU STAFF"`. Sau khi nạp xong, chạy monitor đọc dòng log IP được cấp và báo lại địa chỉ IP đó cho người dùng.
  - Nếu vẫn chưa có cổng COM: Báo cho người dùng biết thiết bị chưa kết nối với máy tính nên chưa thể nạp cấu hình WiFi `"DThU STAFF"`, và do đó thiết bị chưa thể nhận được IP của mạng trường.

## Giải pháp thực hiện
- Chạy lệnh `pio device list` để kiểm tra cổng COM.
- Nếu thành công, chạy `pio run -t upload`.
