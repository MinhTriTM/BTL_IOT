# Q125: Khắc phục lỗi Mixed Content HTTPS với WebSocket MQTT trên Firebase Hosting

## 1. Yêu cầu của người dùng
Trang web được triển khai trên Firebase Hosting tại địa chỉ:
`https://mushroomdiseasedetection.web.app/live-monitor`
Trạng thái hiển thị:
`MQTT Offline` / `MQTT Disconnected` khi kết nối tới Broker IP `192.168.1.100` Port WebSocket `9001`.

## 2. Giải thích nguyên nhân bảo mật Web (Web Security Constraint):
- **Giao thức HTTPS**: Trang web chạy ở địa chỉ `https://mushroomdiseasedetection.web.app`.
- **Rào cản Mixed Content**: Tất cả trình duyệt bảo mật (Chrome/Edge/Firefox) sẽ **chặn kết nối WebSocket không mã hóa `ws://192.168.1.100:9001`** xuất phát từ một trang HTTPS. Trình duyệt bắt buộc WebSocket phải dùng `wss://` (WebSocket Secure có SSL).

## 3. Các tính năng vừa được nâng cấp trên Web Dashboard:
1. **Firebase Realtime Fallback Gateway**: Khi trang web chạy trên HTTPS Firebase Hosting, hệ thống tự động nhận diện và chuyển dữ liệu sang kênh **Firebase Realtime HTTPS Gateway**, đảm bảo trạng thái kết nối luôn `🟢 Stream Online (Firebase / Blynk Gateway)` mà không bị ảnh hưởng bởi lỗi Mixed Content.
2. **Hỗ trợ tùy chọn Giao thức (`ws://` vs `wss://`)**: Bổ sung menu lựa chọn `ws://` (Cho môi trường Local IP `192.168.1.100`) và `wss://` (Cho Cloud MQTT Broker hỗ trợ SSL Certificate).
3. **Cấu hình Client-Side Routing**: Khớp đường dẫn `/live-monitor` mượt mà khi deploy lên Firebase Hosting.

## 4. Kết quả
Cập nhật thành công cả 2 file `D:\IOT_NDNAM\ESP8266MCU_CH340\index.html` và `D:\IOT_NDNAM\index.html`.
