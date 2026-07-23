# Truy vấn Q71: Monitor kiểm tra lỗi USB Host sau khi camera được cấp nguồn ngoài

## Câu hỏi của người dùng
Người dùng báo log Dashboard:
- Số Frame đã nhận: `0`
- Lỗi USB truyền nhận: `0`
- Log sự kiện: `Streaming live video...`

## Suy nghĩ (Thinking) của Agent
- **Kết quả Monitor thực tế**:
  ```
  E (80795) USB HOST: Enqueue URB error: ESP_ERR_INVALID_STATE
  E (80795) USB HOST: Enqueue URB error: ESP_ERR_INVALID_STATE
  W (85195) UVC_CAM: No frame received in 5s
  ```
  - Lỗi `Enqueue URB error: ESP_ERR_INVALID_STATE` vẫn xảy ra ngầm y hệt như lúc chưa cấp nguồn ngoài.
  - Điều này khẳng định: Cấp nguồn ngoài 5V/2A đã giải quyết được việc cấp năng lượng cho camera, nhưng **vấn đề nhiễu tín hiệu truyền dữ liệu USB (D+ và D-)** vẫn chưa được giải quyết.
  - Các dây jumper kết nối tín hiệu vi sai USB Full Speed (12 Mbps) quá dài hoặc tiếp xúc kém, hoặc GND chung nối chưa tốt sẽ làm biến dạng tín hiệu vi sai, khiến USB Host của ESP32-S3 phát hiện lỗi CRC hàng loạt và tự động khóa (halt) endpoint để bảo vệ, gây ra lỗi `Invalid State`.
  - Để loại trừ hoàn toàn nguyên nhân phần mềm, Agent cần xem lại cấu hình `stream_config` và `number_of_urbs` ở cuối file `main.cpp`.

## Giải pháp thực hiện
- Đọc [main.cpp](file:///D:/IOT_NDNAM/esp32_camera_yolo/main/main.cpp) dòng 630-667.
