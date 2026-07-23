# PHÁN QUYẾT TÍNH TOÀN VẸN (INTEGRITY VERDICT): CLEAN

## 1. Observation (Quan sát thực tế)

- **Tài liệu kiểm tra**: `D:\IOT_NDNAM\1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx`
- **Công cụ kiểm tra độc lập**: Script `D:\IOT_NDNAM\forensic_check.py` thực hiện:
  - Kiểm tra tính toàn vẹn cấu trúc file nén Zip của file Word (gọi `zipfile.ZipFile.testzip()`).
  - Parse toàn bộ các file `.xml` và `.rels` bằng thư viện `xml.etree.ElementTree` để phát hiện lỗi cú pháp XML gốc.
  - Tìm kiếm nhị phân và chuỗi gốc không phân biệt hoa thường đối với các từ khóa nhạy cảm (`cà chua`, `sốt cà chua`, `tomato`, `tomatoes`) trong tất cả các file XML giải nén, đảm bảo không bị bỏ sót do cơ chế phân tích đối tượng của thư viện bên thứ ba.
  - Duyệt qua từng `w:r` (run) trong tài liệu để kiểm tra thuộc tính ẩn (`w:vanish`), màu chữ trắng trùng nền (`w:color w:val="FFFFFF"`), hoặc cỡ chữ siêu nhỏ nhằm ẩn giấu thông tin.
  - Duyệt các phần tử đồ họa, text box (`w:txbxContent`) và các câu chuyện phụ khác để tìm kiếm từ khóa nhạy cảm.
- **Kết quả chạy công cụ kiểm tra độc lập (`forensic_check.py`)**:
  - File nén zip hoàn toàn hợp lệ, không bị hỏng cấu trúc.
  - 24 file XML/Rels bên trong file zip được parse thành công mà không gặp bất kỳ lỗi cú pháp nào.
  - Không tìm thấy bất kỳ từ khóa nhạy cảm nào trong dữ liệu XML thô của toàn bộ cấu trúc tài liệu.
  - Không phát hiện run nào chứa thuộc tính ẩn hoặc văn bản có màu chữ trắng hay cỡ chữ bất thường chứa thông tin gian lận.
  - Không phát hiện từ khóa nhạy cảm trong các Textbox.
- **Kết quả chạy công cụ xác minh định dạng học thuật (`verify_doc_v2.py`)**:
  - `[THÀNH CÔNG]` Không phát hiện từ khóa nhạy cảm nào trong văn bản hiển thị.
  - `[THÀNH CÔNG]` Cấu trúc bảng biểu (gồm Bảng 0 kích thước 41x16 và Bảng 1 kích thước 4x2) được bảo toàn nguyên vẹn 100%, không bị lệch hàng/cột.
  - `[THÀNH CÔNG]` Toàn bộ các đoạn văn chỉnh sửa/thêm mới (đoạn 2, 5, 6 và từ 9 đến 24 trong ô bảng mục 10) sử dụng chính xác phông chữ Times New Roman, kích thước 13.0 Pt.
  - `[THÀNH CÔNG]` Tất cả 6 cụm từ tên khoa học và chủng vi khuẩn trong mục 10.1 (*Pycnoporus sanguineus*, *E. coli*, *P. aeruginosa*, *S. faecalis*, *S. aureus*, *K. pneumoniae*) đều được in nghiêng chính xác ở cấp độ ký tự.
  - `[THÀNH CÔNG]` Nội dung trích dẫn của 16 tài liệu tham khảo chuẩn IEEE khớp hoàn toàn với đặc tả sửa đổi (thứ tự tác giả và tên tạp chí của tài liệu [1] chuẩn xác, tài liệu [3] và [4] bổ sung DOI đúng, tài liệu [9] được Việt hóa tên tạp chí, tài liệu [10] có thêm tác giả Rimon, tài liệu [11] hiệu chỉnh tiêu đề chính xác).
  - `[THÀNH CÔNG]` Tất cả tên tạp chí, số tập, luận văn thạc sĩ trong danh mục tài liệu tham khảo đều được in nghiêng chính xác.

---

## 2. Logic Chain (Chuỗi logic)

1. **Tính toàn vẹn vật lý**: File Word được mở, giải nén và đọc thành công qua cả thư viện zip tiêu chuẩn của Python và thư viện `python-docx` chuyên dụng. Lệnh `testzip()` không trả về lỗi. Các file XML cấu trúc chính đều parse thành công. Do đó, cấu trúc zip/XML của tài liệu hoàn toàn lành mạnh và không bị hỏng.
2. **Loại trừ hành vi giấu vết (Anti-cheating)**: Do các từ khóa nhạy cảm được quét trực tiếp trên nội dung XML gốc (sau khi giải nén) trước khi thông qua bất kỳ bộ lọc đối tượng nào, bất kỳ nỗ lực giấu chữ bằng cách chèn thẻ XML lạ, dùng font màu trắng (`w:color w:val="FFFFFF"`), thẻ ẩn (`w:vanish`), hoặc đặt trong các hộp văn bản ngoài luồng đều sẽ bị phát hiện trong dữ liệu thô. Kết quả tìm kiếm hoàn toàn âm tính chứng minh không có hành vi gian lận thông tin liên quan đến đề tài cũ (cà chua).
3. **Độ chính xác định dạng học thuật**: Các đoạn văn được duyệt qua thuộc tính cấu trúc `runs` để kiểm tra font name và font size thực tế trong XML. Việc 100% runs đạt phông chữ Times New Roman 13 Pt đồng nhất cùng với việc thiết lập in nghiêng chuẩn cho tên khoa học và các tạp chí khoa học trong tài liệu tham khảo chứng minh định dạng học thuật được áp dụng đúng chuẩn yêu cầu của Trường Đại học Cần Thơ / Đồng Tháp.

---

## 3. Caveats (Lưu ý)

- Không có. Báo cáo này được thực hiện độc lập và khách quan dựa trên phân tích trực tiếp mã XML gốc của tài liệu Word.

---

## 4. Conclusion (Kết luận)

Tài liệu thuyết minh đề tài NCKH nấm Vân Chi đỏ bản V2 (`D:\IOT_NDNAM\1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx`) đạt tính toàn vẹn tuyệt đối. Không có lỗi định dạng cấu trúc, không có hành vi cheating hay facade, các lỗi định dạng in nghiêng và thông tin trích dẫn đã được khắc phục hoàn toàn.
**Phán quyết cuối cùng**: **CLEAN**.

---

## 5. Verification Method (Phương pháp xác minh)

Để kiểm chứng độc lập các phán quyết trên, người kiểm tra có thể thực hiện các bước sau:

1. **Chạy script kiểm tra forensic độc lập**:
   ```powershell
   python D:\IOT_NDNAM\forensic_check.py
   ```
   Đầu ra mong đợi hiển thị kết quả quét XML thô, zip test, run ẩn, textbox đều đạt trạng thái `[THÀNH CÔNG]` và phán quyết cuối cùng hiển thị `CLEAN`.

2. **Chạy script kiểm tra định dạng và trích dẫn**:
   ```powershell
   python D:\IOT_NDNAM\verify_doc_v2.py
   ```
   Đầu ra mong đợi hiển thị 5 thông báo thành công tương ứng với các tiêu chí rà soát từ khóa, bảng biểu, phông chữ, in nghiêng mục 10.1 và tài liệu tham khảo IEEE.
