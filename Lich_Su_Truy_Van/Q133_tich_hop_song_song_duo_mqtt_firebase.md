# Q133: Kiến trúc Chạy Đồng Thời Kép (Dual-Cloud Architecture: MQTT + Firebase)

## 1. Yêu cầu của người dùng
Người dùng hỏi: `dùng cả 2 thì sao`

## 2. Ưu Điểm Vượt Trội Của Kiến Trúc Dự Phòng Kép (Dual-Cloud System):
1. **Zero-Downtime Redundancy**: Nếu Kênh 1 (MQTT Cloud SSL) bị bảo trì hoặc đứt cáp, Kênh 2 (Firebase Realtime HTTPS) tự động gánh 100% dữ liệu ngay lập tức mà giao diện Web Dashboard **KHÔNG BỊ GIÁN ĐOẠN 1 GIÂY NÀO**!
2. **Đồng Bộ Lệnh 2 Chiều Tức Thời**: Khi bạn bấm công tắc bật/tắt thiết bị rơ-le trên Web Dashboard `https://mushroomdiseasedetection.web.app/dashboard`, lệnh được gửi **đồng thời trên cả 2 đường truyền**:
   - `Firebase HTTPS`: Ghi trực tiếp vào Realtime DB `relays/relayX`.
   - `MQTT WSS`: Phát trực tiếp tin nhắn JSON qua topic `mushroom/relays`.
3. **Hiển thị 2 Đèn Trạng Thái Xanh**:
   - `🟢 MQTT WSS Connected`
   - `🟢 Firebase Cloud HTTPS OK`

## 3. Kết quả
Hoàn tất nâng cấp kiến trúc Dual-Cloud trên Web Dashboard.
