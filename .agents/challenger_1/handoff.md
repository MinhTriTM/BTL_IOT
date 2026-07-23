# Handoff Report — Challenger 1
**Dự án**: Hoàn thiện thuyết minh đề tài NCKH nấm Vân Chi đỏ  
**Thời gian**: 2026-07-10T00:09:45+07:00

---

## 1. Observation (Quan sát)
- **Kiểm chứng định dạng file Word (`verify_doc.py`):**
  - Đã chạy script `verify_doc.py` thành công. Log ghi nhận trong `verify_result.txt` cho thấy:
    - Rà soát từ khóa nhạy cảm: **KHÔNG** phát hiện bất kỳ vết tích nào của các từ khóa `"cà chua"`, `"sốt cà chua"`, `"tomato"`, `"tomatoes"`.
    - Cấu trúc bảng biểu: Có 2 bảng (Bảng 0: 41 hàng x 16 cột; Bảng 1: 4 hàng x 2 cột) được giữ nguyên vẹn.
    - Cấu trúc ô mục 10: Ô tại `Bảng 0, Hàng 18, Cột 0` chứa chính xác 25 đoạn văn (khớp hoàn hảo với kỳ vọng 25 đoạn văn).
    - Phông chữ & Kích thước: Toàn bộ 25 đoạn văn trong ô mục 10 đều sử dụng font **Times New Roman** với cỡ chữ **13.0 Pt** (không có lỗi font pha tạp).
- **Xác minh khớp nối nhãn trích dẫn:**
  - Nhãn trích dẫn từ `[1]` đến `[7]` (các công trình của TS. Trần Đức Tường) xuất hiện trong mục 10.1 (Trong nước) theo đúng thứ tự thời gian và ngữ cảnh khoa học.
  - Nhãn trích dẫn từ `[8]` và `[9]` xuất hiện trong mục 10.1 tương ứng với các nghiên cứu của Trần Thu Hương và Nguyễn Quốc Nhựt.
  - Nhãn trích dẫn từ `[10]` đến `[13]` xuất hiện trong mục 10.2 (Ngoài nước) tương ứng với các nghiên cứu phân loại nấm.
  - Nhãn trích dẫn từ `[14]` đến `[16]` xuất hiện trong mục 10.2 tương ứng với các nghiên cứu phát hiện đối tượng và ước lượng kích thước.
  - Tất cả nhãn trích dẫn trong văn bản trỏ chính xác đến số thứ tự tài liệu trong danh mục Tài liệu tham khảo ở cuối mục 10. Không có sự sai lệch thứ tự hay nhầm lẫn nhãn.
- **Đối chiếu chi tiết tài liệu của TS. Trần Đức Tường (`[1]` - `[7]`):**
  - **Tài liệu [1]**: File PDF `3421-Bài báo-398-1-10-20210422.pdf`.
    - Tác giả in trên PDF: `Trần Đức Tường1*, Võ Thị Thu Duyên2, Dương Xuân Chữ3 và Bùi Thị Minh Diệu4`.
    - Tác giả ghi trong trích dẫn: `T. Đ. Tường, D. X. Chữ, V. T. T. Duyên, và B. T. M. Diệu`.
    - Tên tạp chí trên PDF: `Tạp chí Khoa học Trường Đại học Cần Thơ`.
    - Tên tạp chí ghi trong trích dẫn: `Tạp chí Khoa học Đại học Cần Thơ`.
  - **Tài liệu [2]**: File PDF `DTHUJS.85.pdf`.
    - Tác giả, tiêu đề, tạp chí, tập, số, trang, năm, DOI trùng khớp 100%.
  - **Tài liệu [3]**: File PDF `CTUMP.1342.pdf`.
    - Tác giả, tiêu đề, tạp chí, số, trang, năm trùng khớp 100%. Thiếu DOI (thực tế bài báo có DOI: `10.58490/ctump.2023i64.1342`).
  - **Tài liệu [4]**: File PDF `CTUMP.1783.pdf`.
    - Tác giả, tiêu đề, tạp chí, số, trang, năm trùng khớp 100%. Thiếu DOI (thực tế bài báo có DOI: `10.58490/ctump.2023i69.1783`).
  - **Tài liệu [5], [6], [7]**: File PDF tương ứng. Trùng khớp 100% tất cả thông tin bao gồm cả DOI.
- **Phát hiện thêm ở các tài liệu ngoài (`[8]` - `[16]`):**
  - **Tài liệu [9]**: File `17+Nguyen+Quoc+Nhut,+Duong+Thi+Kim+Chi.pdf`.
    - Tên tạp chí in trên PDF là `Tạp chí Khoa học Đại học Thủ Dầu Một` (bằng tiếng Việt). Trích dẫn lại dùng tên dịch tiếng Anh `Thu Dau Mot University Journal of Science`.
  - **Tài liệu [10]**: File `AI-Driven_Mycology_Transfer_Learning_for_Automated_Mushroom_Species_Identification.pdf`.
    - Tác giả in trên PDF gồm 6 người: MD Hasan Ahmad, Sajib Bormon, Sohanur Rahman Sohag, Hasanur Rahman Shishir, Rimon, Sabbir Hossain Antar.
    - Trích dẫn ghi: `M. H. Ahmad, S. R. Sohag, S. Bormon, H. R. Shishir, and S. H. Antar`. Bỏ sót tác giả `Rimon`.
  - **Tài liệu [11]**: File `2820-11790-1-PB.pdf`.
    - Tiêu đề trên PDF: `"Improving Accuracy through Optimal Use of Deep Learning Techniques for Mushroom Image Classification"`.
    - Tiêu đề ghi trong trích dẫn: `"Improving accuracy in deep learning-based mushroom image classification through optimal use of classification techniques,"`.

---

## 2. Logic Chain (Chuỗi logic)
- **Từ kết quả `verify_doc.py` và `verify_result.txt`:**
  - Vì không tìm thấy các chuỗi `"cà chua"`, `"tomato"` trong bất kỳ đoạn văn nào (cả trong lẫn ngoài bảng), ta kết luận file Word đã sạch hoàn toàn từ khóa cà chua.
  - Vì số lượng đoạn văn trong ô mục 10 là 25 và phông chữ của tất cả các run trong các đoạn văn này đều là `Times New Roman 13.0 Pt`, ta kết luận định dạng font chữ của mục 10 đã tuân thủ đúng quy định thiết kế.
- **Từ việc trích xuất văn bản mục 10.1 và 10.2:**
  - Do các nhãn trích dẫn số xuất hiện liên tục và trỏ chính xác đến các tài liệu tương ứng theo thứ tự từ `[1]` đến `[16]`, ta kết luận liên kết trích dẫn trong văn bản hoàn toàn khớp với danh mục Tài liệu tham khảo.
- **Từ đối chiếu PDF của TS. Trần Đức Tường:**
  - Sự đảo thứ tự tác giả ở tài liệu [1] (Chữ xếp trước Duyên, trong khi thực tế Duyên xếp trước Chữ) và thiếu chữ "Trường" trong tên tạp chí là lỗi nhập liệu thủ công cần được điều chỉnh.
- **Từ đối chiếu các file PDF ngoài:**
  - Việc thiếu tác giả `Rimon` ở tài liệu [10] và tiêu đề bị ghi sai ở tài liệu [11] là lỗi trích dẫn cần được khắc phục để đảm bảo tính học thuật chính xác 100%.

---

## 3. Caveats (Lưu ý)
- Các tài liệu `[14]`, `[15]`, và `[16]` không có file PDF tương ứng trong thư mục `D:\IOT_NDNAM\Schoolar\`. Việc xác định tính chính xác của các tài liệu này dựa trên việc đối chiếu với thông tin thư mục trực tuyến (Google Scholar/IEEE) qua file `schoolar.txt` nhưng chưa thể kiểm chứng trực tiếp bằng file PDF vật lý.

---

## 4. Conclusion (Kết luận)
- File Word thuyết minh đạt yêu cầu về phông chữ (Times New Roman 13 Pt), cấu trúc bảng biểu, và đã loại bỏ hoàn toàn các từ khóa cà chua.
- Các nhãn trích dẫn khớp nối nhất quán với danh sách tài liệu tham khảo.
- **Các điểm sai lệch phát hiện cần chỉnh sửa:**
  - **Tài liệu [1]**:
    - Thay đổi thứ tự tác giả từ: `T. Đ. Tường, D. X. Chữ, V. T. T. Duyên, và B. T. M. Diệu` thành `T. Đ. Tường, V. T. T. Duyên, D. X. Chữ, và B. T. M. Diệu`.
    - Sửa tên tạp chí từ: `Tạp chí Khoa học Đại học Cần Thơ` thành `Tạp chí Khoa học Trường Đại học Cần Thơ`.
  - **Tài liệu [9]**:
    - Sửa tên tạp chí từ: `Thu Dau Mot University Journal of Science` thành `Tạp chí Khoa học Đại học Thủ Dầu Một` để đồng bộ ngôn ngữ và nhất quán với các tài liệu tiếng Việt khác.
  - **Tài liệu [10]**:
    - Thêm tác giả `Rimon` vào trích dẫn: `M. H. Ahmad, S. R. Sohag, S. Bormon, H. R. Shishir, Rimon, and S. H. Antar`.
  - **Tài liệu [11]**:
    - Sửa lại tiêu đề bài báo thành: `"Improving Accuracy through Optimal Use of Deep Learning Techniques for Mushroom Image Classification"`.
- **Khuyến nghị bổ sung DOI để tăng độ hoàn thiện:**
  - **Tài liệu [3]**: Thêm `DOI: 10.58490/ctump.2023i64.1342`.
  - **Tài liệu [4]**: Thêm `DOI: 10.58490/ctump.2023i69.1783`.

---

## 5. Verification Method (Phương pháp xác minh)
- Chạy lại script `verify_doc.py` để xác thực định dạng và từ khóa.
- Đọc file `paragraphs_text.txt` để kiểm tra các trích dẫn trong văn bản.
- Xem trực tiếp các file PDF trong `D:\IOT_NDNAM\Schoolar\` để tự đối chiếu các lỗi trích dẫn đã nêu.
