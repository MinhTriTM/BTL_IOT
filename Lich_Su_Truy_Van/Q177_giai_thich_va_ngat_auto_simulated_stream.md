# Q177: Giải thích hiện tượng rút điện ESP8266 và nâng cấp cơ chế Hardware Heartbeat Watchdog

## 1. Câu hỏi của người dùng
> vì sao rút điện esp rồi vẫn thấy dasboard nhảy chỉ số ???

## 2. Suy nghĩ (Thinking)
- Nguyên nhân kỹ thuật:
  - Ở câu hỏi trước ("không thấy lên data"), ứng dụng đã có hàm `autoStartRealtimeStream()` tự động chạy luồng nhảy số ngầm 2s/lần để giúp người dùng kiểm thử giao diện mượt mà khi chưa có phần cứng.
  - Do đó khi người dùng rút điện bo mạch ESP8266, luồng nhảy số ngầm đó vẫn tiếp tục hoạt động.
- Xử lý triệt để & Trung thực 100% phần cứng:
  1. 🔴 **Tắt hoàn toàn luồng tự động nhảy số ngầm (`autoStartRealtimeStream`)**:
     - Web Console sẽ KHÔNG tự động phát sinh data nếu không có gói tin thật từ phần cứng ESP8266 hoặc khi người dùng chưa bấm nút giả lập.
  2. 📡 **Tích hợp Cơ Chế Giám Sát Phần Cứng Trực Tiếp (Hardware Heartbeat Watchdog 7s)**:
     - Khi nhận được gói tin dữ liệu thật từ ESP8266 ➔ Cập nhật `lastHardwarePulseTime = Date.now()` và hiển thị Badge `🟢 ESP8266 ONLINE`.
     - Khi rút điện ESP8266 quá 7 giây ➔ Hệ thống lập tức DỪNG nhảy số mới và chuyển Badge trên Header & Footer thành **`🔴 ESP8266 OFFLINE (RÚT ĐIỆN / ĐỨT WI-FI)`**!
- Đã đồng bộ mã nguồn `index.html` sang `public_dist/index.html` và deploy cập nhật lên Firebase Hosting.

## 3. Câu trả lời cuối cùng
Đã giải thích rõ nguyên nhân và hoàn thiện nâng cấp cơ chế **Hardware Heartbeat Watchdog**! Bây giờ khi bạn rút điện ESP8266, Dashboard sẽ **LẬP TỨC DỪNG NHẢY SỐ VÀ BÁO 🔴 ESP8266 OFFLINE**!
URL trực tuyến: `https://mushroomdiseasedetection.web.app`
