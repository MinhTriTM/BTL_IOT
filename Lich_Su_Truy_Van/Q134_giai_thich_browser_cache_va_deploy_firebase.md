# Q134: Giải thích lý do hiển thị Cache cũ trên Web và Hướng dẫn Refresh

## 1. Yêu cầu của người dùng
Người dùng thắc mắc vì sao trên giao diện của họ vẫn hiển thị dòng chữ:
`MQTT Disconnected`
`WiFi OK`
`Robot: --%`

## 2. Nguyên nhân & Giải thích Kỹ thuật:
- **Bộ Nhớ Đệm Trình Duyệt Web (Browser Cache)**: Trình duyệt web (Chrome/Edge) đang lưu lại bản lưu trang web HTML cũ từ trước đó. Khi bạn mở lại link, trình duyệt load lại bản Cache cũ mà chưa tải mã nguồn `index.html` Dual-Cloud mới.
- **Biến Robot: --%**: Giá trị `--%` là nhãn mặc định khi trang web bắt đầu khởi tạo DOM trước khi nhận mảng dữ liệu telemetry.

## 3. Giải pháp Khắc Phục Nhanh 100%:
1. Bấm tổ hợp phím **`Ctrl + F5`** (hoặc **`Ctrl + Shift + R`**) trên trình duyệt web để xóa Cache và nạp lại trang cứng (Hard Refresh).
2. Chạy lệnh `firebase deploy --only hosting` đẩy bản `index.html` mới lên Server Firebase Cloud.

## 4. Kết quả
Ghi log truy vấn Q134.
