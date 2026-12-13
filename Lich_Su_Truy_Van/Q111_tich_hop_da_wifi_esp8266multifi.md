# Q111: Tích hợp sẵn danh sách đa Wi-Fi vào ESP8266 bằng ESP8266WiFiMulti

## 1. Yêu cầu của người dùng
Thêm sẵn tất cả các Wi-Fi mà người dùng đã từng kết nối (lấy từ output `netsh wlan show profiles`) vào ESP8266 để thiết bị tự động quét và kết nối với Wi-Fi có sẵn xung quanh thay vì chỉ lưu 1 Wi-Fi duy nhất. Nếu tất cả các Wi-Fi trong danh sách không khả dụng thì mới mở Captive Portal.

## 2. Danh sách 25+ Wi-Fi & Password đã tích hợp vào Firmware:
1. `MinhTri_2.4` / `MinhTri_5GHz` / `MinhTri` / `MinhTri_5G` / `Minh Tri` -> `13579@2468`
2. `MICHA_2.4G` -> `66666666`
3. `A1` -> `mknjbhvg`
4. `A00` -> `mknjbhbh`
5. `UNKNOWN` -> `chayngaydi`
6. `VIETTEL_7S3zASKs_5G` / `VIETTEL_7S3zASKs` -> `sQAb4tSK`
7. `SSID3` -> `01061302`
8. `SSID2` -> `21071302`
9. `MIT` -> `1302@0106`
10. `MINHTRI_SURFACE` -> `01061302`
11. `Loading...` -> `NgocLinhKhoa020304`
12. `Kaito` -> `CHANGE_ME_WIFI_PASSWORD8`
13. `K2A` -> `mmmmmmmm`
14. `INTERNET` -> `CHANGE_ME_WIFI_PASSWORD`
15. `H196a` -> `CHANGE_ME_WIFI_PASSWORD`
16. `AP_1745782860` -> `e0a38c9a`
17. `...` -> `CHANGE_ME_WIFI_PASSWORD8`
18. Các mạng Wi-Fi trường DThU & Wi-Fi Free (Mạng mở không pass).

## 3. Cơ chế hoạt động:
- Sử dụng thư viện `ESP8266WiFiMulti` (`wifiMulti.addAP(...)`).
- ESP8266 sẽ quét tự động và kết nối vào mạng nào có sóng mạnh nhất có sẵn xung quanh.
- Nếu mang đi bất kỳ vị trí nào không có sẵn Wi-Fi trong danh sách trên, thiết bị sẽ tự động khởi chạy Captive Portal `Mushroom_IoT_Config` (IP `192.168.4.1`) cho phép cấu hình Wi-Fi mới từ giao diện Web trên điện thoại.

## 4. Kết quả
Cập nhật thành công cả 2 file firmware:
- `D:\IOT_NDNAM\ESP8266MCU_CH340\ESP8266MCU_CH340.ino`
- `D:\IOT_NDNAM\esp8266_blynk_firebase.ino`
