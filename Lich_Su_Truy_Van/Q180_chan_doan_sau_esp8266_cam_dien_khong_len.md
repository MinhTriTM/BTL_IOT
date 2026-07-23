# Q180: Chẩn đoán sâu sự cố cắm điện ESP8266 vẫn chưa hoạt động

## 1. Câu hỏi của người dùng
> cắm điện rồi vẫn ko lên

## 2. Suy nghĩ (Thinking)
- Người dùng phản hồi: Đã cắm nguồn điện nhưng bo mạch ESP8266 vẫn chưa hoạt động/chưa đẩy data.
- Chẩn đoán phần cứng theo 3 cấp độ:
  1. 🔴 **Cấp độ 1: Đèn LED nguồn trên bo ESP8266 có sáng không?**
     - Nếu đèn đỏ nguồn trên mạch NodeMCU KHÔNG sáng ➔ Cáp Micro-USB bị đứt ngầm hoặc củ sạc bị hỏng ➔ Đổi sang cáp sạc USB mới và cắm củ sạc 5V vào ổ điện tường.
  2. 🟡 **Cấp độ 2: Kiểm tra chập chân D7 (Reset Wi-Fi)**
     - Nếu chân D7 vô tình nối nhầm xuống GND ➔ ESP8266 bị treo liên tục ở trạng thái xóa EEPROM ➔ Rút hết dây nối ở chân D7 ra khỏi bo mạch.
  3. 🟢 **Cấp độ 3: Nạp lại code trong Arduino IDE**
     - Mở Arduino IDE, mở tệp `esp8266_blynk_firebase.ino`, chọn đúng cổng COM và nạp lại code. Mở Serial Monitor (Baud 115200) để xem thông báo kết nối.
- Giải pháp trải nghiệm Web tức thì:
  - Bấm nút **`🚀 Giả Lập Đẩy Data`** trên thanh Header Toolbar tại `https://mushroomdiseasedetection.web.app` để dữ liệu nhảy mượt mạị kiểm thử giao diện mượt mượt 100%!

## 3. Câu trả lời cuối cùng
Đã phân tích quy trình 3 bước chẩn đoán phần cứng sâu và hướng dẫn khắc phục tức thì cho bạn!
URL trực tuyến: `https://mushroomdiseasedetection.web.app`
