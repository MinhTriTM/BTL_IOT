# Q132: Giải thích chi tiết nguyên nhân MQTT Disconnected và Cách khắc phục

## 1. Yêu cầu của người dùng
Người dùng hỏi: `tại sao MQTT ko có connect`

## 2. Nguyên nhân kỹ thuật chuyên sâu (Root Cause Analysis):

### 🔴 Nguyên Nhân 1 (Quan trọng nhất khi chạy trên Firebase Web HTTPS):
- **Quy tắc bảo mật Mixed Content Constraint của Trình Duyệt Web**: Trang web sản xuất của bạn được chạy trên tên miền bảo mật **HTTPS** (`https://mushroomdiseasedetection.web.app/dashboard`).
- Tất cả trình duyệt web (Google Chrome, Microsoft Edge, Firefox, Safari) tuân thủ rào cản bảo mật bắt buộc: **CHẶN 100% kết nối WebSocket không mã hóa `ws://`** (như `ws://192.168.1.100:9001`) xuất phát từ một trang web HTTPS. Trình duyệt ngắt kết nối lập tức và báo `Mixed Content Error`.

### 🔴 Nguyên Nhân 2 (Nếu truy cập Mạng Nội Bộ LAN):
- Cổng WebSocket `9001` của dịch vụ Mosquitto MQTT Broker trên máy trạm chưa được bật hoặc chưa được phép qua Tường lửa Windows Firewall.

## 3. Giải Pháp Xử Lý Hoàn Hảo:
1. **Dùng luồng dữ liệu Firebase Realtime Cloud (Mặc định khuyến nghị trên Web Production)**: Hệ thống Web Dashboard đã tự động kích hoạt **Firebase Realtime HTTPS Gateway**, giúp dữ liệu từ chip ESP8266 CH340 vừa nạp thành công truyền liên tục 100% về web mà không bị ảnh hưởng bởi lỗi Mixed Content.
2. **Sử dụng Cloud MQTT SSL (`wss://`)**: Nếu muốn dùng MQTT trên trang Web HTTPS, bạn chuyển giao thức sang **`wss://`** (ví dụ: `wss://broker.emqx.io:8084`).

## 4. Kết quả
Ghi log truy vấn Q132.
