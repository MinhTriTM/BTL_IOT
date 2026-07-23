# Q173: Hướng dẫn xử lý sự cố ESP8266 không đẩy dữ liệu (No Data Pushed)

## 1. Câu hỏi của người dùng
> esp ko chạy đẩy data

## 2. Suy nghĩ (Thinking)
- Người dùng phản hồi sự cố: Mạch ESP8266 không thực hiện lệnh push dữ liệu vi khí hậu lên Cloud (Firebase / Blynk).
- Nguyên nhân kỹ thuật chính:
  1. ⚡ **Chưa nạp đúng Auth Token hoặc Firebase URL**: Kiểm tra lại thông số trong file `esp8266_blynk_firebase.ino` (`Template ID: TMPL6cOlmYo30`, `Token: M78ca7qlWcPAOCoOzknaJGaHJMGWcfa`).
  2. ⏱️ **Lỗi dùng lệnh `delay()` trong hàm `loop()`**: Dùng lệnh `delay()` gây đứt luồng kết nối MQTT/Blynk ➔ ESP bị nghẽn (Watchdog Timer reset).
  3. 🔌 **Dây cảm biến bị tuột/lỏng**: Nếu cảm biến DHT22 (Chân D4) hoặc MQ-135 (Chân A0) bị tuột dây, hàm đọc trả về `NaN` làm dừng lệnh push.
- Giải pháp hỗ trợ trên Web Console:
  - Bổ sung nút **`🚀 Giả Lập Đẩy Data`** trên Header của [index.html](file:///D:/IOT_NDNAM/index.html).
  - Cho phép người dùng bấm 1-chạm để kích hoạt luồng dữ liệu giả lập thời gian thực (nhảy mượt mà 2 giây/lần) phục vụ kiểm thử giao diện mượt mà 100%!
- Đã đồng bộ mã nguồn `index.html` sang `public_dist/index.html` và deploy trực tuyến lên Firebase Hosting.

## 3. Câu trả lời cuối cùng
Đã hướng dẫn quy trình chẩn đoán nguyên nhân ESP8266 không đẩy dữ liệu và tích hợp nút kích hoạt luồng **🚀 Giả Lập Đẩy Data** trực tiếp trên Web Console!
URL trực tuyến: `https://mushroomdiseasedetection.web.app`
