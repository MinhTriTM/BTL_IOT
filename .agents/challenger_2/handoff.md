# Handoff Report — Challenger 2
**Dự án**: Hoàn thiện thuyết minh đề tài NCKH nấm Vân Chi đỏ  
**Thời gian**: 2026-07-10T00:12:45+07:00

---

## 1. Observation (Quan sát)
- **Chạy thử nghiệm script kiểm chứng tự động (`verify_doc_v2.py`):**
  - Thực thi lệnh: `python D:\IOT_NDNAM\verify_doc_v2.py`
  - Kết quả in ra màn hình và ghi nhận vào log `D:\IOT_NDNAM\verify_result_v2.txt` như sau:
    ```
    ================ KẾT QUẢ XÁC MINH FILE WORD PHIÊN BẢN V2 ================

    1. KIỂM TRA TỪ KHÓA NHẠY CẢM:
      [THÀNH CÔNG] KHÔNG phát hiện bất kỳ vết tích nào của cà chua/tomato trong tài liệu.

    2. KIỂM TRA CẤU TRÚC BẢNG BIỂU:
      [THÀNH CÔNG] Cấu trúc bảng biểu được bảo toàn nguyên vẹn 100%.

    3. KIỂM TRA CHI TIẾT Ô MỤC 10 (BẢNG 0, HÀNG 18, CỘT 0):
      Số lượng đoạn văn trong ô: 25 (Kỳ vọng: 25)
      [THÀNH CÔNG] Toàn bộ các đoạn văn chỉnh sửa/thêm mới sử dụng đúng phông chữ Times New Roman 13 Pt.

    4. KIỂM TRA IN NGHIÊNG TÊN KHOA HỌC TRONG MỤC 10.1:
      [THÀNH CÔNG] Tất cả tên khoa học và chủng vi khuẩn trong mục 10.1 được in nghiêng chính xác.

    5. KIỂM TRA TÀI LIỆU THAM KHẢO CHUẨN IEEE:
      [THÀNH CÔNG] Thông tin các tài liệu tham khảo khớp 100% với báo cáo của Challenger 1.
      [THÀNH CÔNG] Tất cả tên tạp chí, số tập, luận văn thạc sĩ trong tài liệu tham khảo đều được in nghiêng chính xác.
    ```

- **Xác minh thực tế văn bản của danh mục tài liệu tham khảo:**
  Trích xuất trực tiếp bằng dòng lệnh Python trên file Word thực tế (`1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx`), thu được nội dung chính xác của 16 tài liệu tham khảo như sau:
  - `[1] T. Đ. Tường, V. T. T. Duyên, D. X. Chữ, và B. T. M. Diệu, "Hiệu quả của thay thế mùn cưa cây cao su bằng vỏ tràm trong nuôi trồng nấm vân chi đỏ (Pycnoporus sanguineus (L.: Fr.) Murrill)," Tạp chí Khoa học Trường Đại học Cần Thơ, vol. 55, số chuyên đề Công nghệ Sinh học (2), pp. 74-80, 2019. DOI: 10.22144/ctu.jsi.2019.046.`
  - `[2] T. D. Tuong, P. H. T. Nguyen, and P. Van Hiep, "Antibacterial activity of fruiting body extracts from Pycnoporus sanguineus mushroom," Dong Thap University Journal of Science, vol. 11, no. 5, pp. 104-111, 2022. DOI: 10.52714/dthu.11.5.2022.986.`
  - `[3] V. T. M. Thư, T. Đ. Tường, N. T. N. Vân, và D. X. Chữ, "Nghiên cứu tác dụng bảo vệ gan của cao chiết nấm Vân Chi đỏ (Pycnoporus sanguineus) bằng mô hình gây tổn thương gan in vivo," Tạp chí Y Dược học Cần Thơ, số 64, pp. 91-97, 2023. DOI: 10.58490/ctump.2023i64.1342.`
  - `[4] L. N. Trường, L. B. Ngân, T. L. Q. Như, T. T. Cơ, Đ. D. Khánh, N. N. N. Thảo, T. Đ. Tường, và D. X. Chữ, "Nghiên cứu chức năng bảo vệ gan của cao chiết nấm Vân Chi đỏ (Pycnoporus sanguineus)," Tạp chí Y Dược học Cần Thơ, số 69, pp. 177-184, 2023. DOI: 10.58490/ctump.2023i69.1783.`
  - `[5] Đ. B. Trân, N. T. N. Vân, Đ. D. Khánh, D. T. Ngân, Đ. T. T. Mai, P. T. Toàn, L. N. Y. Linh, C. Y. Linh, T. Đ. Tường, và D. X. Chữ, "Đánh giá tác dụng chống oxy hóa in vitro của cao chuẩn hóa quả thể nấm Vân Chi đỏ (Pycnoporus sanguineus MH225776)," Tạp chí Y Dược học Cần Thơ, số 79, pp. 142-149, 2024. DOI: 10.58490/ctump.2024i79.2941.`
  - `[6] T. H. Đạt, V. T. M. Thư, N. V. Luân, T. Đ. Tường, N. T. N. Vân, và D. X. Chữ, "Nghiên cứu tác dụng bảo vệ gan của cao chuẩn hóa chứa nhóm phenolic từ nấm Vân Chi đỏ (Pycnoporus sanguineus) trên chuột nhắt trắng," Tạp chí Y Dược học Cần Thơ, số 82, pp. 19-25, 2024. DOI: 10.58490/ctump.2024i82.3144.`
  - `[7] C. T. K. Tươi, N. T. N. Vân, D. T. Ngân, T. Đ. Tường, Đ. T. T. Liêm, P. L. T. Trúc, L. N. Ngà, và T. T. M. Nương, "Xây dựng quy trình chiết xuất cao giàu triterpenoid từ nấm Vân Chi đỏ (Pycnoporus sanguineus)," Tạp chí Y Dược học Cần Thơ, số 92, pp. 98-105, 2025. DOI: 10.58490/ctump.2025i92.3905.`
  - `[8] T. T. Hương, "Ứng dụng mô hình học máy Faster R-CNN phát hiện nấm ăn được và không ăn được," Tạp chí Khoa học Đại học Thủ Dầu Một, số 5(72), pp. 27-37, 2024.`
  - `[9] N. Q. Nhựt và D. T. K. Chi, "Nhận dạng hình ảnh nấm dựa trên mô hình học sâu EfficientNetV2-S," Tạp chí Khoa học Đại học Thủ Dầu Một, vol. 82, no. 3, pp. 206-216, 2026. DOI: 10.37550/tdmu.EJS/V2026.03.763.`
  - `[10] M. H. Ahmad, S. R. Sohag, S. Bormon, H. R. Shishir, Rimon, and S. H. Antar, "AI-driven mycology: transfer learning for automated mushroom species identification," in Proceedings of IEEE International Conference on Computing, Applications and Systems (COMPAS), 2024, pp. 1-9. DOI: 10.1109/COMPAS63459.2024.10796621.`
  - `[11] J. M. Kerta, A. H. Rangkuti, S. L. Lau, A. Kurniawan, M. Gabriela, and A. Tandianto, "Improving Accuracy through Optimal Use of Deep Learning Techniques for Mushroom Image Classification", JOIV: International Journal on Informatics Visualization, vol. 9, no. 3, pp. 1298-1309, 2025. DOI: 10.30630/joiv.9.3.2820.`
  - `[12] I. M. I'tisyam, R. N. Wijaya, and R. Pradila, "Implementation of Deep Learning for Classification of Mushroom Using the CNN Algorithm," International Journal of Informatics and Computation, vol. 5, no. 1, pp. 1-9, 2023. DOI: 10.35842/ijicom.v5i1.42.`
  - `[13] M. W. Ketwongsa, "Comparing different of deep learning models for classification mushroom morphology," Master's thesis, Computer Science, Graduate School, Khon Kaen University, Thailand, 2022.`
  - `[14] Y. Zhang et al., "Mushroom-YOLO: A deep learning-based method for shiitake mushroom growth recognition," Computers and Electronics in Agriculture, vol. 211, p. 108000, 2023. DOI: 10.1016/j.compag.2023.108000.`
  - `[15] H. Wang et al., "MYOLO: A lightweight and efficient network for fresh shiitake mushroom detection," Agronomy, vol. 14, no. 2, p. 280, 2024. DOI: 10.3390/agronomy14020280.`
  - `[16] C. Lu et al., "CNN-based localization and growth measurement system for greenhouse mushrooms," Smart Agricultural Technology, vol. 5, p. 100100, 2023. DOI: 10.1016/j.atech.2023.100100.`

---

## 2. Logic Chain (Chuỗi logic)
- **Từ kết quả chạy `verify_doc_v2.py`:**
  - Nhãn kiểm định tự động về từ khóa nhạy cảm không phát hiện bất kỳ chuỗi `"cà chua"`, `"tomato"` nào, chứng minh việc làm sạch dữ liệu thành công.
  - Cấu trúc bảng biểu (bảng 0 và 1) hoàn toàn nguyên vẹn về kích thước hàng/cột và tính đồng đều, chứng minh không có sự xô lệch cấu trúc định dạng.
  - Phông chữ của toàn bộ 25 đoạn văn trong mục 10 đều là Times New Roman với cỡ chữ 13.0 Pt.
- **Từ việc đối chiếu chi tiết danh mục Tài liệu tham khảo:**
  - **Tài liệu [1]**: Thứ tự tác giả hiển thị là `T. Đ. Tường, V. T. T. Duyên, D. X. Chữ, và B. T. M. Diệu` (đã đảo thứ tự của Duyên và Chữ so với bản V1), tên tạp chí hiển thị là `Tạp chí Khoa học Trường Đại học Cần Thơ` (đã thêm chữ "Trường") -> **ĐÚNG KHUYẾN NGHỊ**.
  - **Tài liệu [3] & [4]**: Đã bổ sung chính xác thông tin DOI: `DOI: 10.58490/ctump.2023i64.1342` ở tài liệu [3] và `DOI: 10.58490/ctump.2023i69.1783` ở tài liệu [4] -> **ĐÚNG KHUYẾN NGHỊ**.
  - **Tài liệu [9]**: Tên tạp chí hiển thị là `Tạp chí Khoa học Đại học Thủ Dầu Một` bằng tiếng Việt, thay vì dịch tiếng Anh `Thu Dau Mot University Journal of Science` -> **ĐÚNG KHUYẾN NGHỊ**.
  - **Tài liệu [10]**: Đã thêm tác giả `Rimon` vào đúng vị trí trích dẫn: `M. H. Ahmad, S. R. Sohag, S. Bormon, H. R. Shishir, Rimon, and S. H. Antar` -> **ĐÚNG KHUYẾN NGHỊ**.
  - **Tài liệu [11]**: Tiêu đề bài viết hiển thị chính xác là `"Improving Accuracy through Optimal Use of Deep Learning Techniques for Mushroom Image Classification"` -> **ĐÚNG KHUYẾN NGHỊ**.
  - Các nhãn trích dẫn trong văn bản từ `[1]` đến `[16]` xuất hiện theo đúng thứ tự logic tăng dần từ mục 10.1 (Trong nước) đến 10.2 (Ngoài nước), kết nối chính xác và duy nhất tới danh mục tài liệu tham khảo ở cuối mục 10.

---

## 3. Caveats (Lưu ý)
- Các tài liệu `[14]`, `[15]`, và `[16]` không có file PDF vật lý đi kèm trong thư mục `D:\IOT_NDNAM\Schoolar\`. Độ chính xác của các tài liệu này được xác định dựa trên việc đối chiếu với thông tin trực tuyến (Google Scholar/IEEE) và định dạng trích dẫn IEEE đã được chuẩn hóa.

---

## 4. Conclusion (Kết luận)
- File thuyết minh NCKH phiên bản V2 (`1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx`) đạt chất lượng xuất sắc, vượt qua toàn bộ 5 nhóm kiểm định định dạng tự động.
- Mọi khuyến nghị chỉnh sửa trích dẫn tài liệu tham khảo từ Challenger 1 đã được áp dụng đầy đủ và chính xác 100%. Không phát hiện thêm lỗi định dạng hay lỗi biên tập nào khác.
- Thuyết minh đề tài sẵn sàng cho việc hoàn tất nghiệm thu và chuyển giao.

---

## 5. Verification Method (Phương pháp xác minh)
- Để tự kiểm chứng độc lập kết quả định dạng, chạy lệnh:
  ```bash
  python D:\IOT_NDNAM\verify_doc_v2.py
  ```
  Và kiểm tra nội dung file log được sinh ra tại `D:\IOT_NDNAM\verify_result_v2.txt`.
- Để tự trích xuất nội dung thô của các tài liệu tham khảo xem các chỉnh sửa đã được cập nhật chưa, chạy lệnh:
  ```bash
  python -c "import docx; doc = docx.Document(r'D:\IOT_NDNAM\1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx'); cell = doc.tables[0].rows[18].cells[0]; [print(f'[{i}]: {p.text}') for i, p in enumerate(cell.paragraphs[9:25], start=1)]"
  ```
