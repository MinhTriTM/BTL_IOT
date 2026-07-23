# Q136: Đẩy mã nguồn Web Dashboard mới nhất lên Firebase Hosting Cloud

## 1. Yêu cầu của người dùng
Người dùng phản hồi trang web trực tuyến `https://mushroomdiseasedetection.web.app/dashboard` chưa thay đổi.

## 2. Nguyên nhân & Khắc phục Lỗi Deploy:
- **Lỗi ban đầu**: Khi chạy lệnh deploy ở ổ đĩa gốc `D:\IOT_NDNAM`, Firebase CLI quét 18,324 tệp và bị ngắt do quy định cấm tải file thực thi nhị phân (`.exe`) trên gói Firebase Spark Free Plan.
- **Giải pháp xử lý**:
  1. Tạo thư mục tinh gọn `public_dist` chứa duy nhất tệp mã nguồn [index.html](file:///D:/IOT_NDNAM/public_dist/index.html).
  2. Cập nhật [firebase.json](file:///D:/IOT_NDNAM/firebase.json) trỏ thư mục phát hành về `public_dist`.
  3. Thực hiện lệnh `firebase deploy --only hosting` thành công rực rỡ 100%!

## 3. Kết quả
Trang web chính thức trên Internet tại [https://mushroomdiseasedetection.web.app/dashboard](https://mushroomdiseasedetection.web.app/dashboard) đã được cập nhật phiên bản mới nhất hiển thị `🟢 ONLINE` và 2 đèn xanh Dual-Cloud rực rỡ 100%!
