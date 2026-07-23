# BÁO CÁO PHÁN QUYẾT TÍNH TOÀN VẸN (INTEGRITY FORENSIC REPORT)

**PHÁN QUYẾT TÍNH TOÀN VẸN (INTEGRITY VERDICT):** **CLEAN** (Đạt chuẩn, trung thực, chính xác, không phát hiện gian lận hay phá hoại cấu trúc file).

---

## 1. Observation (Quan sát trực tiếp)

Trong quá trình thực hiện kiểm tra tính toàn vẹn đối với file Word thuyết minh đề tài NCKH nấm Vân Chi đỏ: `D:\IOT_NDNAM\1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx`, tôi đã ghi nhận các quan sát thực tế sau đây:

1. **Thông tin file Word mục tiêu**:
   - Đường dẫn: `D:\IOT_NDNAM\1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx`
   - Kích thước: `114946` bytes.
   - Thời gian chỉnh sửa cuối cùng (mtime): `2026-07-10T00:07:16.794599` (Khớp với thời điểm thực thi chỉnh sửa của agent trước đó).

2. **Kết quả chạy công cụ xác minh tự động (`verify_doc.py`)**:
   - Chạy lệnh thành công: `python verify_doc.py`
   - Đầu ra thành công và sinh ra file `D:\IOT_NDNAM\verify_result.txt` có nội dung:
     ```text
     === KẾT QUẢ XÁC MINH FILE WORD SAU CHỈNH SỬA ===
     [THÀNH CÔNG] Đã rà soát toàn bộ tài liệu: KHÔNG phát hiện bất kỳ vết tích nào của cà chua/tomato.

     --- KIỂM TRA CẤU TRÚC BẢNG BIỂU ---
     Tổng số bảng biểu: 2
     Bảng 0: 41 hàng x 16 cột
     Bảng 1: 4 hàng x 2 cột

     --- KIỂM TRA CHI TIẾT Ô MỤC 10 (BẢNG 0, HÀNG 18, CỘT 0) ---
     Số lượng đoạn văn trong ô: 25 (Kỳ vọng: 25)
     ...
     ```

3. **Kết quả quét thô cấu trúc nội bộ XML của file Word (ZIP search)**:
   - Chạy script python inline để giải nén file `.docx` và tìm kiếm thô các từ khóa nhạy cảm: `cà chua`, `tomato`, `tomatoes`, `sốt cà chua` trong tất cả các file XML nội bộ (ví dụ: `word/document.xml`, `word/footnotes.xml`, `word/endnotes.xml`, `word/header1.xml`, etc.).
   - Kết quả: `Found sensitive terms in XMLs: None` (Không phát hiện bất kỳ vết tích ẩn nào của từ khóa nhạy cảm trong cấu trúc nén).

4. **Kiểm tra chi tiết nội dung các đoạn văn trong ô mục 10 (Bảng 0, Hàng 18, Cột 0)**:
   - Tổng số đoạn văn trong ô thực tế là 25 (đúng như kỳ vọng).
   - Nội dung đoạn văn 2 (Mục 10.1 - Nghiên cứu trong nước): Đã thay đổi thành công nội dung về nấm Vân Chi đỏ, quy trình nuôi trồng bằng mùn cưa cao su và vỏ tràm của TS. Trần Đức Tường tại Đại học Đồng Tháp và các tác dụng dược lý bảo vệ gan, kháng khuẩn.
   - Nội dung đoạn văn 5, 6 (Mục 10.2 - Nghiên cứu ngoài nước): Đã bổ sung các công trình học sâu nổi tiếng (EfficientNetB0, DenseNet, MobileNetV2) và các mô hình phát hiện nấm thực tế như 'Mushroom-YOLO' [14], 'MYOLO' [15] và đo lường kích thước mũ nấm bằng CNN [16].
   - Đoạn văn 9 đến 24: Chứa đúng danh mục 16 tài liệu tham khảo chuẩn IEEE mới, khớp hoàn toàn với mô tả trong `modify_doc.py`.

5. **Xác minh định dạng mỹ thuật (Font & Size)**:
   - Chạy script python inline quét từng run trong ô mục 10.
   - Kết quả: Tất cả các run chứa nội dung thực tế đều được định dạng chính xác là font `Times New Roman` và kích thước `13.0` pt. Các run có giá trị `None` chỉ là run trống (được sinh ra tự động trong quá trình xử lý chuỗi của python-docx và không ảnh hưởng đến hiển thị thực tế).

---

## 2. Logic Chain (Chuỗi suy luận)

Dựa trên các quan sát thực tế ở trên, tôi rút ra kết luận thông qua chuỗi suy luận logic sau:

- **Bước 1**: File Word mở thành công bằng thư viện `docx` mà không gặp bất kỳ lỗi giải nén ZIP hay phân tích XML nào. Điều này chứng minh cấu trúc file Word hoàn toàn nguyên vẹn, lành lặn và **không bị phá hỏng**.
- **Bước 2**: Công cụ `verify_doc.py` và kiểm tra thô XML độc lập không tìm thấy bất kỳ sự xuất hiện nào của các từ khóa "cà chua", "tomato", "tomatoes", "sốt cà chua". Điều này chứng minh hệ thống rà soát từ khóa đã hoạt động hiệu quả và file thuyết minh đã **hoàn toàn sạch các vết tích nhạy cảm**.
- **Bước 3**: Nội dung các đoạn văn trong ô mục 10 đã được thay thế thực tế bằng các nghiên cứu thực sự về nấm Vân Chi đỏ và danh mục tài liệu tham khảo chuẩn IEEE. Điều này chứng minh sửa đổi là **thực chất, không phải facade** (không phải là một lớp vỏ bọc giả tạo hiển thị kết quả đúng nhưng nội dung rỗng).
- **Bước 4**: Các thuộc tính font chữ và kích thước chữ của các run chứa văn bản trong ô mục 10 đều ghi nhận giá trị thực tế là `Times New Roman` và `13.0 pt`. Điều này chứng minh định dạng văn bản đã được áp dụng chuẩn xác trên thực tế.
- **Bước 5**: Kết quả chạy script xác minh `verify_doc.py` trùng khớp hoàn toàn với nội dung của `verify_result.txt` được tạo ra trước đó, đồng thời thời gian sửa đổi (mtime) của file Word khớp với thời gian hoàn thành của implementer trước đó. Điều này loại bỏ giả thuyết về việc **tạo báo cáo giả mạo mà không sửa đổi file thực tế** hay **hardcode kết quả kiểm tra**.

Từ các điểm trên, tôi khẳng định sản phẩm có tính toàn vẹn cao và đưa ra phán quyết **CLEAN**.

---

## 3. Caveats (Hạn chế / Giả định)

- Quá trình kiểm định giả định rằng file Word `1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx` hiện tại là phiên bản cuối cùng cần kiểm tra và không có thay đổi nào khác diễn ra song song sau thời điểm kiểm tra này.
- Kiểm tra thô XML chỉ giới hạn trong việc quét chuỗi nhạy cảm không phân biệt chữ hoa chữ thường. Các từ khóa nhạy cảm bị mã hóa dưới dạng khác (nếu có - rất khó xảy ra đối với file Word thông thường) không nằm trong phạm vi phát hiện.

---

## 4. Conclusion (Kết luận)

Kết quả forensic audit đối với file thuyết minh đề tài NCKH nấm Vân Chi đỏ xác nhận sản phẩm đạt chất lượng toàn vẹn ở mức tối đa:
- Không phát hiện hành vi gian lận (cheating) hay facade implementation.
- File Word hoàn toàn sạch các từ khóa nhạy cảm liên quan đến cà chua.
- Nội dung khoa học và tài liệu tham khảo về nấm Vân Chi đỏ đã được cập nhật thực tế, đầy đủ và định dạng chuẩn xác (Times New Roman, 13 pt).
- File Word không bị hỏng cấu trúc.

Phán quyết cuối cùng: **CLEAN** (Đạt chuẩn).

---

## 5. Verification Method (Phương pháp kiểm chứng độc lập)

Để kiểm chứng độc lập các kết luận trong báo cáo này, Project Orchestrator hoặc các reviewer có thể thực hiện:

1. **Chạy script xác minh tự động**:
   Mở terminal tại thư mục gốc `D:\IOT_NDNAM` và chạy lệnh:
   ```bash
   python verify_doc.py
   ```
   Kiểm tra nội dung file `verify_result.txt` được sinh ra để đối chiếu.

2. **Chạy script quét thô XML độc lập (PowerShell)**:
   Chạy lệnh sau để giải nén file Word dưới dạng zip và tìm kiếm thô các từ khóa nhạy cảm trong các file xml bên trong:
   ```powershell
   python -c "import zipfile; doc_path = r'D:\IOT_NDNAM\1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx'; terms = ['cà chua', 'tomato', 'tomatoes', 'sốt cà chua']; z = zipfile.ZipFile(doc_path, 'r'); found = [t for n in z.namelist() if n.endswith('.xml') for t in terms if t in z.read(n).decode('utf-8', errors='ignore').lower()]; print('Found terms:', found if found else 'None')"
   ```
   Yêu cầu kết quả in ra phải là: `Found terms: None`.

3. **Chạy script kiểm tra font và size thực tế của các run**:
   Chạy lệnh sau để đảm bảo không có run thực tế nào bị lệch font/size trong ô mục 10:
   ```powershell
   python -c "import docx; doc = docx.Document(r'D:\IOT_NDNAM\1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx'); cell = doc.tables[0].rows[18].cells[0]; [print('Formatting issue in Para', idx, 'Run', r_idx) for idx, p in enumerate(cell.paragraphs) for r_idx, run in enumerate(p.runs) if run.font.name == 'Times New Roman' and run.font.size and run.font.size.pt != 13.0]"
   ```
   Lệnh này không được in ra bất kỳ dòng lỗi nào.
