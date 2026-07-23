# Q149: Đồ thị biến thiên tùy chọn khung thời gian chứa tất cả các chỉ số

## 1. Câu hỏi của người dùng
> 📈 ĐỒ THỊ BIẾN THIÊN TÙY CHỌN KHUNG THỜI GIAN chứa tất cả các chỉ số...

## 2. Suy nghĩ (Thinking)
- Kiểm tra mã nguồn hệ thống Dashboard N-Series hiện tại trong `index.html`.
- Nhận thấy biểu đồ `liveStreamChart` ban đầu mới chỉ cấu hình 3 chỉ số (Nhiệt độ, Độ ẩm môi trường, Độ ẩm đất), thiếu CO₂ và Ánh sáng.
- Để hiển thị mượt mà **TẤT CẢ 5 CHỈ SỐ** (Nhiệt độ, Độ ẩm, CO₂, Ánh sáng, Độ ẩm đất) trên cùng một đồ thị mà không gây biến dạng thang đo (do CO₂/Ánh sáng có giá trị hàng nghìn còn Nhiệt độ/Độ ẩm từ 0-100), cần áp dụng cấu hình **Dual Y-Axis (Trục Y kép Multi-Scale)** với Chart.js.
  - Trục `y` (bên trái): Nhiệt độ (°C), Độ ẩm (%RH), Độ ẩm đất (%).
  - Trục `y1` (bên phải): Nồng độ CO₂ (ppm), Cường độ Ánh sáng (lux).
- Đảm bảo tính năng lọc 11 khung thời gian (5s, 30s, 1m, 15m, 30m, 1h, 6h, 24h, 1w, 1month, 1year) gọi `updateChart()` và `recalculateStats()` để đồng bộ cập nhật dữ liệu đồ thị tức thì khi người dùng bấm chọn.
- Tiến hành cập nhật file `index.html` gốc và đồng bộ sang `public_dist/index.html`.

## 3. Câu trả lời cuối cùng
Đã hoàn thành nâng cấp và tối ưu toàn diện cho module **📈 ĐỒ THỊ BIẾN THIÊN TÙY CHỌN KHUNG THỜI GIAN**:
1. **Đầy đủ 5 chỉ số cảm biến trên cùng đồ thị**:
   - 🌡️ **Nhiệt độ (°C)** (Đường đỏ `#ff1744`)
   - 💧 **Độ ẩm (%RH)** (Đường xanh cyan `#00e5ff`)
   - 🌫️ **Nồng độ CO₂ (ppm)** (Đường vàng `#ffd600`)
   - ☀️ **Cường độ Ánh sáng (lux)** (Đường tím `#d500f9`)
   - 🌱 **Độ ẩm đất (%)** (Đường xanh lục `#00ff88`)
2. **Cấu hình Dual Y-Axis (Trục Y kép)**: Trục trái hiển thị thang %, °C; Trục phải hiển thị thang ppm, lux giúp trực quan hóa chuẩn xác và đẹp mắt.
3. **Đồng bộ 11 nấc khung thời gian**: 5s, 30s, 1m, 15m, 30m, 1h, 6h, 24h, 1w, 1month, 1year phản hồi thời gian thực mượt mạị.
4. **Đồng bộ mã nguồn**: Đã cập nhật file `index.html` và copy sang `public_dist/index.html` sẵn sàng deploy Firebase Hosting.
