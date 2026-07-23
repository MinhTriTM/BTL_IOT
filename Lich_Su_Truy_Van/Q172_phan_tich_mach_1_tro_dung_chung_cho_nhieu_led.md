# Q172: Phân tích kỹ thuật sơ đồ mạch 1 Điện trở dùng chung cho nhiều đèn LED

## 1. Câu hỏi của người dùng
> chỉ 1 trở thì sao. GND >> trở >> đèn 1,2,3... >> 3v3

## 2. Suy nghĩ (Thinking)
- Phân tích kỹ thuật điện tử mạch mắc song song nhiều LED qua 1 điện trở hạn dòng chung: `GND ➔ Điện trở R ➔ [LED 1, LED 2, LED 3 mắc song song] ➔ 3.3V / GPIO`.
- Hiện tượng & Rủi ro thực tế:
  1. ⚡ **Đèn sáng KHÔNG ĐỀU (Chỉ 1 LED sáng)**: Do các LED đơn luôn có điện áp sụt $V_f$ lệch nhau một lượng nhỏ. LED nào có $V_f$ thấp hơn sẽ dẫn trước và ghim điện áp ➔ Làm các LED còn lại không đủ áp mở ➔ Chỉ 1 con sáng, các con khác bị tắt.
  2. ⚡ **Cháy dây chuyền Domino**: LED gánh dòng trước bị nóng và cháy ➔ Dòng dồn tiếp sang con LED thứ 2 ➔ Cháy tiếp con thứ 2 ➔ Cháy hỏng toàn bộ chuỗi LED.
  3. ⚡ **Sụt độ sáng khi bật thêm LED**: Dòng bị chia nhỏ làm tất cả các LED đều bị tối đi khi bật nhiều LED cùng lúc.
- Lời khuyên chuẩn kỹ thuật:
  - Đúng nhất: Mỗi LED nên đi kèm 1 con trở riêng biệt.
  - An toàn nhất: Cắm trực tiếp các chân D1, D2, D5, D6 của ESP8266 vào **Module 4 Relay 5V** (vì trên Module Relay đã hàn sẵn trở SMD 1kΩ riêng cho từng kênh).
- Đã cập nhật phân tích vào Module 8 của `index.html` và deploy phát hành lên Firebase Hosting.

## 3. Câu trả lời cuối cùng
Đã giải đáp chi tiết phân tích nguyên lý kỹ thuật và rủi ro của sơ đồ mạch 1 Điện trở dùng chung cho nhiều LED!
URL trực tuyến: `https://mushroomdiseasedetection.web.app`
