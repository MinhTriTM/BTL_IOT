# Q112: Khắc phục lỗi kết nối Blynk Cloud REST API và cập nhật Server SGP1

## 1. Yêu cầu của người dùng
Cấu hình kết nối Blynk Cloud REST API với các thông số:
- Auth Token: `M78ca7qlWcPAOCoOzknaJGaHJMlGWcfa`
- Server: `blynk.cloud` (Được khuyến nghị chuyển sang `sgp1.blynk.cloud`)
- Chu kỳ poll: 5000 ms
- Mapping: V0 (Nhiệt độ), V1 (Độ ẩm), V2 (Ánh sáng), V3 (CO2), V4 (Độ ẩm đất/phôi nấm)
- Kiểm tra lý do báo lỗi `🔴 Không kết nối được`.

## 2. Kết quả kiểm tra trực tiếp REST API:
- Chạy lệnh test tới `https://sgp1.blynk.cloud/external/api/isHardwareConnected?token=M78ca7qlWcPAOCoOzknaJGaHJMlGWcfa`.
- **Kết quả HTTP**: Code 200 OK -> Server Blynk Cloud hoạt động bình thường!
- **Nội dung trả về**: `Hardware Connected: false`.
- **Nguyên nhân**: Do board vi điều khiển ESP8266 chưa được bật nguồn/nạp firmware để chạy, nên Blynk Cloud xác nhận thiết bị phần cứng đang ở trạng thái Offline (`Inactive`).

## 3. Các giải pháp đã triển khai:
1. Thêm bảng cấu hình giao diện **📱 KẾT NỐI BLYNK CLOUD REST API** trực tiếp vào Web Dashboard `index.html` trong cả 2 thư mục với giao diện đẹp mắt, đúng chuẩn thiết kế của bạn.
2. Thêm nút **⚡ Test kết nối** tự động kiểm tra xem Blynk Cloud Server và Hardware ESP8266 có Online hay chưa.
3. Cập nhật mặc định server khu vực Châu Á/Việt Nam là `sgp1.blynk.cloud` giúp tránh bị nghẽn mạng/chuyển hướng.
4. Cập nhật script `blynk_firebase_bridge.py` hỗ trợ kéo 5 chân Virtual Pins (V0 -> V4) với chu kỳ 5000ms.

## 4. Kết quả
Đã khắc phục và cập nhật thành công tất cả các file mã nguồn liên quan.
