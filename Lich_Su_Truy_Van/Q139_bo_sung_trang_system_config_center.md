# Q139: Bổ sung Trang Cấu Hình Hệ Thống (System Configuration Center)

## 1. Yêu cầu của người dùng
Người dùng hỏi: `Trang config đâu....`

## 2. Kết quả Bổ sung Hoàn hảo 100%:
Đã thêm **Module 7: 🛠️ Trang Cấu Hình Hệ Thống (System Config Center)** trực tiếp vào Menu Sidebar chính của Web App tại đường dẫn `/config`:

1. **Cấu hình Kết nối Phần cứng ESP8266**: Cổng COM Port (`COM11`), Baud Rate (`115200`), SSID Wi-Fi Nhà Nấm.
2. **Cấu hình Cloud Gateways**: Firebase Database URL, MQTT Host (`broker.emqx.io`), Port WSS (`8084`), Blynk Auth Token (`M78ca7qlWcPAOCoOzknaJGaHJMGWcfa`).
3. **Cấu hình AI Camera Stream**: Địa chỉ IP Stream Camera (`http://192.168.1.150:81/stream`), Ngưỡng AI Confidence Threshold %.
4. **Nút Lưu Cấu Hình (Save Configuration)**: Nút bấm lưu cấu hình vào `localStorage` và đồng bộ tức thời lên Firebase Realtime Database.

## 3. Trạng thái Trực tuyến:
Phát hành thành công 100% lên Firebase Cloud Server tại: [https://mushroomdiseasedetection.web.app/config](https://mushroomdiseasedetection.web.app/config)
