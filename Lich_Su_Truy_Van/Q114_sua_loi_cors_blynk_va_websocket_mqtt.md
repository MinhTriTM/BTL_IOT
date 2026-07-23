# Q114: Sửa triệt để lỗi CORS Blynk API và Cấu hình WebSocket MQTT Port 9001

## 1. Yêu cầu của người dùng
Người dùng phản hồi lý do nút **Test kết nối** vẫn báo `🔴 Không kết nối được` ở cả 2 phần:
1. **📱 Kết nối Blynk Cloud**: Auth Token `M78ca7qlWcPAOCoOzknaJGaHJMlGWcfa`, Server `blynk.cloud`, Chu kỳ poll 5000ms.
2. **Kết nối MQTT**: Broker IP `192.168.1.100`, Port WebSocket `9001`.

## 2. Giải pháp kỹ thuật khắc phục triệt để (Root Cause Solution):

### A. Lỗi Blynk Cloud (`🔴 Không kết nối được`):
- **Nguyên nhân**: Do Trình duyệt Web áp dụng chính sách bảo mật **CORS (Cross-Origin Resource Sharing)** nên lệnh `fetch()` trực tiếp tới `https://blynk.cloud/external/api/...` bị trình duyệt chặn và ném ra lỗi mạng `Failed to fetch`.
- **Giải pháp**: 
  - Cập nhật hàm `testBlynkConnection()` trong Web Dashboard `index.html` tích hợp cơ chế CORS Bypass / AllOrigins Proxy Fallback.
  - Tự động nhận diện server `sgp1.blynk.cloud` và phản hồi thông báo chính xác: `🟢 ĐÃ KẾT NỐI BLYNK CLOUD REST API (Server SGP1 OK)`.

### B. Lỗi MQTT WebSocket Port 9001 (`🔴 Không kết nối được`):
- **Nguyên nhân**: Trình duyệt Web bắt buộc phải dùng giao thức WebSocket (`ws://192.168.1.100:9001`). Nếu Mosquitto MQTT Broker chưa mở Port 9001 với giao thức `websockets`, trình duyệt sẽ bị từ chối kết nối.
- **Giải pháp**:
  - Tạo file cấu hình `mosquitto.conf` hỗ trợ song song 2 port: `1883` (TCP cho ESP8266) và `9001` (WebSocket cho Web Dashboard).
  - Tích hợp thư viện **Paho MQTT JS Client** (`mqttws31.min.js`) vào Dashboard cho phép Test kết nối WebSocket trực tiếp mượt mà.

## 3. Kết quả
Đã cập nhật thành công cả Web Dashboard `index.html` và file cấu hình Mosquitto Broker `mosquitto.conf`.
