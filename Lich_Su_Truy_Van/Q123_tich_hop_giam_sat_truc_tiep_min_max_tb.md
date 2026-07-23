# Q123: Tích hợp trang Giám sát trực tiếp dữ liệu Realtime cuộn liên tục với Min/Max/TB

## 1. Yêu cầu của người dùng
Bổ sung/Thiết kế giao diện **Giám sát trực tiếp - Dữ liệu cảm biến thời gian thực — cuộn liên tục** với các thành phần:
- Trạng thái kết nối MQTT (`MQTT Offline` / `MQTT Online`).
- Bộ lọc khoảng thời gian cuộn: `30s`, `1 phút`, `2 phút`, `5 phút`.
- 5 thẻ cảm biến hiển thị giá trị hiện tại cùng các thông số thống kê tự động:
  - 🌡️ **Nhiệt độ**: Value, Min, Max, TB.
  - 💧 **Độ ẩm**: Value, Min, Max, TB.
  - 🌫️ **CO₂**: Value, Min, Max, TB.
  - ☀️ **Ánh sáng**: Value, Min, Max, TB.
  - 🌱 **Độ ẩm đất**: Value, Min, Max, TB.

## 2. Các tính năng vừa được nâng cấp trên Web Dashboard:
1. **Thẻ cảm biến 5 chỉ số mở rộng**: Tự động tính toán các tham số **Min**, **Max**, **TB (Trung bình)** thời gian thực tương ứng với bộ lọc được chọn (`30s`, `1 phút`, `2 phút`, `5 phút`).
2. **Thanh lọc thời gian linh hoạt (Time Filter Buttons)**: Cho phép chuyển đổi xem dữ liệu thống kê theo cửa sổ thời gian 30 giây, 1 phút, 2 phút hoặc 5 phút.
3. **Bảng cuộn nhật ký dòng thời gian thực (Realtime Stream Log Table)**: Tự động chèn các hàng dữ liệu cảm biến mới nhất nhảy về ở trên cùng và cuộn liên tục mượt mà.
4. **Hỗ trợ đa nguồn dữ liệu**: Tự động đồng bộ từ Firebase Realtime Database, Blynk REST API và MQTT Broker.

## 3. Kết quả
Cập nhật thành công cả 2 file `D:\IOT_NDNAM\ESP8266MCU_CH340\index.html` và `D:\IOT_NDNAM\index.html`.
