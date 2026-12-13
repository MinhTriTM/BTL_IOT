# Q179: Giải đáp và hướng dẫn khi ESP8266 cắm điện nhưng báo Disconnected

## 1. Câu hỏi của người dùng
> 🔴 ESP8266 Disconnected (Đã ngắt nguồn)
> 🟢 Firebase Cloud HTTPS OK
> 📶 Pinout Mapping Ready
> cắm rồi mà

## 2. Suy nghĩ (Thinking)
- Người dùng phản hồi: Đã cắm nguồn ESP8266 nhưng giao diện Web vẫn đang báo `🔴 ESP8266 Disconnected`.
- Phân tích nguyên nhân kỹ thuật:
  1. 📶 **ESP8266 chưa nhận Wi-Fi nhà bạn**: Mới nạp code hoặc cắm điện ở mạng mới, ESP8266 chưa có tên & mật khẩu Wi-Fi ➔ Nó đang ở chế độ phát Wi-Fi AP tên `Mushroom_IoT_Config` (IP `192.168.4.1`).
  2. ⏱️ **Thời gian chờ Watchdog 7s ngắn**: Khoảng thời gian nạp Wi-Fi và gửi gói REST API ban đầu mất 10-15s nên Watchdog cũ 7s bị báo chớp ngắt quãng.
- Hành động xử lý:
  - Nới rộng thời gian chờ Heartbeat Watchdog trên Web từ 7s lên **15s** để không bị báo chớp ngắt quãng.
  - Hướng dẫn người dùng 2 thao tác cực dễ: Dùng điện thoại kết nối Wi-Fi `Mushroom_IoT_Config` (Pass `CHANGE_ME_WIFI_PASSWORD`) nhập mật khẩu Wi-Fi nhà ➔ ESP8266 lập tức báo `🟢 ESP8266 ONLINE` xanh rực!
- Đã đồng bộ mã nguồn `index.html` sang `public_dist/index.html` và deploy cập nhật lên Firebase Hosting.

## 3. Câu trả lời cuối cùng
Đã giải đáp nguyên nhân và hướng dẫn 2 bước kết nối Wi-Fi cho ESP8266, đồng thời nâng thời gian chờ Watchdog lên 15 giây!
URL trực tuyến: `https://mushroomdiseasedetection.web.app`
