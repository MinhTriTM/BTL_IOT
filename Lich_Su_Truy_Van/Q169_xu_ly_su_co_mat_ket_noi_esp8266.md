# Q169: Hướng dẫn xử lý sự cố bị mất kết nối ESP8266 NodeMCU

## 1. Câu hỏi của người dùng
> bị mất kết nối esp rồi

## 2. Suy nghĩ (Thinking)
- Người dùng gặp sự cố bị mất kết nối giữa bo mạch vi điều khiển ESP8266 NodeMCU với hệ thống Cloud / Wi-Fi.
- Phân tích nguyên nhân & Hướng dẫn xử lý 4 bước:
  1. 📶 **Mất kết nối Wi-Fi (Tự bật Captive Portal AP)**: Khi đứt Wi-Fi, ESP8266 tự phát ra Wi-Fi tên `Mushroom_IoT_Config` (Pass: `CHANGE_ME_WIFI_PASSWORD`). Dùng điện thoại kết nối vào Wi-Fi này, trang Web chọn Wi-Fi mới sẽ tự nảy ra (hoặc gõ IP `192.168.4.1`) để nhập lại mật khẩu Wi-Fi!
  2. ⚡ **Sụt áp nguồn 5V khi bật 4 Relay**: Đổi cáp USB sang cắm Củ sạc điện thoại 5V-2A (không cắm cổng USB 2.0 máy tính sụt áp).
  3. 🔘 **Reset Wi-Fi bằng phần cứng**: Bấm giữ nút cắm chân D7 xuống GND trong 3 giây để xóa Wi-Fi cũ.
  4. 🔄 **Bấm nút Reset cứng**: Bấm nút đen RST trên góc mạch NodeMCU.
- Đã bổ sung nút **📡 Sửa Mất Kết Nối ESP** trên Header của Web Console tại `index.html` và deploy cập nhật lên Firebase Hosting (`https://mushroomdiseasedetection.web.app`).

## 3. Câu trả lời cuối cùng
Đã hướng dẫn chi tiết 4 bước khắc phục sự cố mất kết nối ESP8266 và chèn công cụ chẩn đoán tức thì trên giao diện Web Console trực tuyến!
URL trực tuyến: `https://mushroomdiseasedetection.web.app`
