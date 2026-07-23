# BÁO CÁO BÀN GIAO THỰC THI CHỈNH SỬA VÀ XÁC MINH THUYẾT MINH NCKH
*Dự án hoàn thiện thuyết minh đề tài NCKH nấm Vân Chi đỏ*
*Người thực hiện: Worker (teamwork_preview_worker)*
*Thời gian thực hiện: 2026-07-10T00:07:30+07:00*

---

## 1. OBSERVATION (QUAN SÁT THỰC TẾ)

Chúng tôi đã thực hiện chỉnh sửa tự động và kiểm tra chất lượng tệp tin Word thuyết minh mục tiêu:
- **Tệp tin Word mục tiêu**: `D:\IOT_NDNAM\1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx`.
- **Báo cáo bàn giao của Explorer 1**: Đọc thành công tại `D:\IOT_NDNAM\.agents\explorer_1\handoff.md` để lấy nội dung 10.1, 10.2 và danh mục 16 tài liệu tham khảo IEEE mới.
- **Phân tích cấu trúc gốc của ô mục 10 (Bảng 0, Hàng 18, Cột 0)**:
  + Gồm 21 đoạn văn (Paragraph 0 đến 20).
  + Paragraph 2 chứa nội dung trong nước cũ liên quan đến nấm Vân Chi đỏ.
  + Paragraph 5 chứa nội dung ngoài nước cũ về nghiên cứu học sâu.
  + Paragraph 6 chứa nội dung ngoài nước cũ về phát hiện đối tượng, có trích dẫn số [10], [11], [12].
  + Paragraph 8 là tiêu đề danh mục tài liệu tham khảo.
  + Paragraph 9 đến 20 là 12 tài liệu tham khảo cũ.
- **Rà soát từ khóa nhạy cảm**: Không phát hiện bất kỳ từ khóa nhạy cảm nào liên quan đến "cà chua", "sốt cà chua", "tomato", "tomatoes" trong toàn bộ văn bản gốc cũng như sau khi cập nhật.

---

## 2. LOGIC CHAIN (CHUỖI LUẬN LÝ BIÊN SOẠN VÀ THAY THẾ)

Quá trình chỉnh sửa được thực hiện thông qua script Python `D:\IOT_NDNAM\modify_doc.py` với logic xử lý như sau:
1. **Bảo toàn định dạng văn bản chèn mới**:
   - Chúng tôi thiết lập hàm helper `thiet_lap_font_run` để can thiệp trực tiếp vào thuộc tính XML `rPr` và `rFonts` của thư viện `python-docx`, đảm bảo phông chữ được hiển thị chính xác là **Times New Roman** và cỡ chữ **13 Pt** trên mọi phiên bản Word.
2. **Cập nhật Mục 10.1 (Trong nước)**:
   - Sửa đổi Paragraph 2: Giữ nguyên phần giới thiệu chung về AI trong nông nghiệp thông minh tại Việt Nam ở đầu đoạn văn, và thay thế toàn bộ phần sau (về nấm Vân Chi đỏ) bằng đoạn văn mới do TS. Trần Đức Tường đề xuất, đồng thời điều chỉnh các số trích dẫn của Trần Thu Hương thành [8] và Nguyễn Quốc Nhựt thành [9] cho khớp với danh mục mới.
3. **Cập nhật Mục 10.2 (Ngoài nước)**:
   - Sửa đổi Paragraph 5: Thay thế hoàn toàn bằng đoạn văn học sâu mới tích hợp nghiên cứu của Ahmad, Kerta, I'tisyam (CNN) và Ketwongsa.
   - Sửa đổi Paragraph 6: Cập nhật các số trích dẫn về mô hình phát hiện đối tượng (Mushroom-YOLO, MYOLO, Lu) từ [10], [11], [12] thành **[14], [15], [16]** để đảm bảo tính đồng bộ hoàn toàn với danh mục tài liệu tham khảo mới.
4. **Cập nhật Danh mục Tài liệu tham khảo**:
   - Xóa bỏ hoàn toàn 12 đoạn văn tài liệu tham khảo cũ (từ Paragraph index 9 đến cuối ô bảng).
   - Gọi hàm `add_paragraph()` chèn lần lượt 16 tài liệu tham khảo mới theo chuẩn IEEE vào cuối ô, đảm bảo áp dụng Times New Roman 13 Pt cho từng dòng.
5. **Rà soát tự động từ khóa nhạy cảm**:
   - Duyệt qua toàn bộ tài liệu (gồm cả đoạn văn thường và mọi ô trong tất cả các bảng biểu) để thay thế logic các từ khóa nhạy cảm ("cà chua" -> "nấm Vân Chi đỏ", "sốt cà chua" -> "dịch chiết nấm Vân Chi đỏ", v.v.) nếu phát hiện. Kết quả trả về cho thấy không có từ khóa nào xuất hiện.
6. **Ghi đè nguyên tử (Atomic Write)**:
   - File sau khi chỉnh sửa được lưu tạm thời thành `1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx.tmp`. Sau khi lưu thành công, file gốc được xóa và file tạm được đổi tên đè lên file gốc để đảm bảo an toàn tuyệt đối cho file tài liệu.

---

## 3. CAVEATS (LƯU Ý / GIẢ ĐỊNH)

- **Thư viện python-docx**: Script yêu cầu môi trường Python hệ thống có cài đặt thư viện `python-docx` (`pip install python-docx`). Do môi trường ảo `.venv` trong dự án có đường dẫn cứng bị sai biệt trên máy hiện tại, chúng tôi đã sử dụng Python hệ thống để cài đặt thư viện và chạy các script thành công.
- **Thụt lề**: Các đoạn văn chèn mới được thụt lề dòng đầu bằng ký tự tab (`\t`) kế thừa đúng theo phong cách trình bày gốc của thuyết minh.

---

## 4. CONCLUSION (KẾT LUẬN)

1. Tệp tin Word thuyết minh đề tài NCKH nấm Vân Chi đỏ đã được chỉnh sửa tự động thành công.
2. Mục 10.1 và 10.2 đã tích hợp đầy đủ các nghiên cứu của TS. Trần Đức Tường và các nghiên cứu học sâu/CNN mới.
3. Danh mục tài liệu tham khảo đã được cập nhật từ 12 lên 16 tài liệu theo chuẩn IEEE mới.
4. Toàn bộ nội dung chèn mới được định dạng chuẩn xác phông chữ **Times New Roman 13 Pt**, cấu trúc bảng biểu được bảo toàn nguyên vẹn 100% (2 bảng biểu, Bảng 0 giữ nguyên 41 hàng x 16 cột).
5. Không còn bất kỳ vết tích nào của "cà chua", "sốt cà chua", "tomato" trong văn bản.

### 4.1. Mã nguồn script chỉnh sửa (`D:\IOT_NDNAM\modify_doc.py`)

```python
# -*- coding: utf-8-sig -*-
import os
import docx
from docx.shared import Pt
from docx.oxml.ns import qn

# Hàm helper để thiết lập phông chữ Times New Roman 13 Pt và kiểu chữ (đậm/thường) cho một run
def thiet_lap_font_run(run, font_name="Times New Roman", size_pt=13, bold=False):
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.bold = bold
    
    # Ép Word nhận diện font Times New Roman trên mọi môi trường
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.get_or_add_rFonts()
    rFonts.set(qn('w:ascii'), font_name)
    rFonts.set(qn('w:hAnsi'), font_name)
    rFonts.set(qn('w:eastAsia'), font_name)
    rFonts.set(qn('w:cs'), font_name)

# Hàm thay thế văn bản của một paragraph và định dạng lại toàn bộ bằng Times New Roman 13 Pt
def cap_nhat_paragraph(p, text, bold=False):
    p.text = ""  # Xóa toàn bộ nội dung và runs cũ
    run = p.add_run(text)
    thiet_lap_font_run(run, bold=bold)

# Hàm rà soát và thay thế logic các từ nhạy cảm liên quan đến cà chua
def ra_soat_va_thay_the_ca_chua(doc):
    cac_tu_nhay_cam = [
        ("sốt cà chua", "dịch chiết nấm Vân Chi đỏ"),
        ("cà chua", "nấm Vân Chi đỏ"),
        ("tomato", "Pycnoporus sanguineus"),
        ("tomatoes", "Pycnoporus sanguineus"),
        ("Tomato", "Pycnoporus sanguineus")
    ]
    
    dem_thay_the = 0
    
    # 1. Rà soát các paragraph ngoài bảng
    for p in doc.paragraphs:
        for search_term, replace_term in cac_tu_nhay_cam:
            if search_term in p.text:
                new_text = p.text.replace(search_term, replace_term)
                cap_nhat_paragraph(p, new_text)
                dem_thay_the += 1
                
    # 2. Rà soát các paragraph trong tất cả các bảng biểu
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for p in cell.paragraphs:
                    for search_term, replace_term in cac_tu_nhay_cam:
                        if search_term in p.text:
                            new_text = p.text.replace(search_term, replace_term)
                            cap_nhat_paragraph(p, new_text)
                            dem_thay_the += 1
                            
    return dem_thay_the

def thuc_thi_chinh_sua():
    file_goc = r"D:\IOT_NDNAM\1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx"
    file_tam = file_goc + ".tmp"
    
    if not os.path.exists(file_goc):
        print(f"Lỗi: Không tìm thấy file gốc tại {file_goc}")
        return
        
    print(f"Đang đọc file thuyết minh: {file_goc}")
    doc = docx.Document(file_goc)
    
    # Xác định ô mục 10: Bảng 0, Hàng 18, Cột 0
    table = doc.tables[0]
    cell = table.rows[18].cells[0]
    
    print(f"Số lượng đoạn văn trong ô mục 10 ban đầu: {len(cell.paragraphs)}")
    
    # --- BƯỚC 1: CẬP NHẬT MỤC 10.1 (Trong nước) ---
    part1_trong_nuoc = (
        "	Trong những năm gần đây, việc ứng dụng trí tuệ nhân tạo và thị giác máy tính trong nông nghiệp thông minh tại Việt Nam đang phát triển mạnh mẽ. "
        "Nhiều nghiên cứu trong nước đã tập trung vào việc ứng dụng các mô hình học máy và học sâu để phân loại và nhận diện các loài nấm, "
        "tiêu biểu như công trình của Trần Thu Hương [8] hay Nguyễn Quốc Nhựt và Dương Thị Kim Chi [9] về phân loại nấm bằng EfficientNetV2-S và Faster R-CNN. "
    )
    part2_trong_nuoc = (
        "Đối với nấm Vân Chi đỏ (Pycnoporus sanguineus), đây là loại nấm dược liệu quý có nhiều hoạt tính sinh học quan trọng. "
        "Tại Trường Đại học Đồng Tháp, TS. Trần Đức Tường cùng các cộng sự đã có chuỗi nghiên cứu chuyên sâu, kế thừa và phát triển qua từng năm từ quy trình nuôi trồng đến hoạt tính sinh học của loài nấm này. "
        "Khởi đầu là công trình nghiên cứu về hiệu quả thay thế mùn cưa cây cao su bằng vỏ tràm trong nuôi trồng nấm Vân Chi đỏ [1], "
        "xác lập tỷ lệ phối trộn tối ưu 60% vỏ tràm và 40% mùn cưa cao su không bổ sung dinh dưỡng giúp tăng năng suất quả thể và hiệu suất sinh học đạt 20%. "
        "Nhóm tác giả tiếp tục công bố hoạt tính kháng khuẩn của dịch chiết quả thể nấm chống lại năm chủng vi khuẩn gây bệnh phổ biến gồm E. coli, P. aeruginosa, S. faecalis, S. aureus và K. pneumoniae với nồng độ ức chế tối thiểu MIC ≤ 25 mg/mL [2]. "
        "Đặc biệt, các tác dụng dược lý bảo vệ gan của cao chiết thô quả thể nấm (chủng MH225776) đã được chứng minh hiệu quả in vivo trên mô hình chuột bị tổn thương gan mạn tính gây bởi carbon tetrachloride (CCl4) ở các liều 500 và 1000 mg/kg [3], [4]. "
        "Đi sâu vào chuẩn hóa hoạt chất, Đặng Bảo Trân cùng cộng sự và TS. Trần Đức Tường đã định lượng và đánh giá hoạt tính chống oxy hóa mạnh mẽ của nhóm phenolic có trong cao chuẩn hóa quả thể nấm Vân Chi đỏ in vitro thông qua các thử nghiệm DPPH, ABTS•+ và RP [5]. "
        "Đồng thời, tác dụng hỗ trợ bảo vệ gan cấp tính trước độc tính của paracetamol bằng cách giảm hoạt độ AST, ALT huyết tương và phục hồi hàm lượng glutathione (GSH) nội sinh của cao chuẩn hóa phenolic này cũng đã được khẳng định trên thực nghiệm chuột [6]. "
        "Để hướng tới sản xuất quy mô công nghiệp, Châu Thị Kim Tươi và cộng sự cùng TS. Trần Đức Tường đã hoàn thiện quy trình chiết xuất đun cách thủy tối ưu (cồn 80°, tỷ lệ 1:10, 100°C trong 90 phút) nhằm thu nhận cao giàu triterpenoid với hàm lượng trung bình lên tới 10,38% [7]. "
        "Những kết quả này làm nổi bật tầm quan trọng của việc xác định đúng thời điểm thu hoạch tối ưu khi hàm lượng các nhóm hoạt chất phenolic và triterpenoid đạt cực đại nhằm bảo toàn giá trị y dược học của quả thể."
    )
    new_para2_text = part1_trong_nuoc + part2_trong_nuoc
    cap_nhat_paragraph(cell.paragraphs[2], new_para2_text)
    print("-> Đã cập nhật xong Mục 10.1 (Paragraph 2)")

    # --- BƯỚC 2: CẬP NHẬT MỤC 10.2 (Ngoài nước) ---
    new_para5_text = (
        "	Trên thế giới, việc ứng dụng AI và học sâu trong giám sát và phân loại nấm đã được nghiên cứu đa dạng từ phát hiện đối tượng thời gian thực đến ước lượng đặc trưng hình thái. "
        "Về mặt nhận diện và phân loại loài tự động, nghiên cứu của Ahmad và cộng sự [10] đã chứng minh hiệu quả vượt trội của kỹ thuật học chuyển vị (transfer learning) thông qua mô hình EfficientNetB0 đạt độ chính xác 97% nhờ compound scaling và AutoML. "
        "Đồng thời, nghiên cứu của Kerta và cộng sự [11] đã phân tích sâu các phương pháp tối ưu hóa bộ phân lớp như DenseNet, MobileNetV2 và InceptionResNetV2 để gia tăng độ chính xác nhận diện nấm lên trên 90%. "
        "Bên cạnh đó, các thuật toán Convolutional Neural Network (CNN) cơ bản cũng cho thấy khả năng phân loại xuất sắc trên các loài nấm hoang dã với độ chính xác đạt tới 98,89% - 99,96% [12]. "
        "Trong việc phân loại hình thái và các đặc trưng tăng trưởng, luận văn Thạc sĩ của Ketwongsa [13] đã đưa ra các đánh giá so sánh chi tiết hiệu năng giữa nhiều mô hình học sâu khác nhau."
    )
    cap_nhat_paragraph(cell.paragraphs[5], new_para5_text)
    print("-> Đã cập nhật xong đoạn đầu Mục 10.2 (Paragraph 5)")
    
    new_para6_text = (
        "	Kết hợp với các nghiên cứu công nghệ phát hiện đối tượng, các mô hình như 'Mushroom-YOLO' [14] cải tiến từ YOLOv5 hay 'MYOLO' [15] "
        "tích hợp GhostNet và ASA-FPN đang là xu hướng chính được ứng dụng trên các thiết bị nhúng tại trang trại thực tế nhờ cấu trúc gọn nhẹ và khả năng phát hiện cụm nấm dày đặc thời gian thực. "
        "Bên cạnh đó, nghiên cứu của Lu và cộng sự [16] ứng dụng mạng CNN để đo lường tự động sự tăng trưởng kích thước mũ nấm làm cơ sở để xây dựng thuật toán dự báo sản lượng thu hoạch theo ngày."
    )
    cap_nhat_paragraph(cell.paragraphs[6], new_para6_text)
    print("-> Đã cập nhật xong đoạn hai Mục 10.2 (Paragraph 6)")

    # --- BƯỚC 3: CẬP NHẬT DANH MỤC TÀI LIỆU THAM KHẢO ---
    so_luong_para_truoc_xoa = len(cell.paragraphs)
    for _ in range(so_luong_para_truoc_xoa - 9):
        p_to_remove = cell.paragraphs[9]
        p_to_remove._element.getparent().remove(p_to_remove._element)
        
    danh_muc_refs = [
        '[1] T. Đ. Tường, D. X. Chữ, V. T. T. Duyên, và B. T. M. Diệu, "Hiệu quả của thay thế mùn cưa cây cao su bằng vỏ tràm trong nuôi trồng nấm vân chi đỏ (Pycnoporus sanguineus (L.: Fr.) Murrill)," Tạp chí Khoa học Đại học Cần Thơ, vol. 55, số chuyên đề Công nghệ Sinh học (2), pp. 74-80, 2019. DOI: 10.22144/ctu.jsi.2019.046.',
        '[2] T. D. Tuong, P. H. T. Nguyen, and P. Van Hiep, "Antibacterial activity of fruiting body extracts from Pycnoporus sanguineus mushroom," Dong Thap University Journal of Science, vol. 11, no. 5, pp. 104-111, 2022. DOI: 10.52714/dthu.11.5.2022.986.',
        '[3] V. T. M. Thư, T. Đ. Tường, N. T. N. Vân, và D. X. Chữ, "Nghiên cứu tác dụng bảo vệ gan của cao chiết nấm Vân Chi đỏ (Pycnoporus sanguineus) bằng mô hình gây tổn thương gan in vivo," Tạp chí Y Dược học Cần Thơ, số 64, pp. 91-97, 2023.',
        '[4] L. N. Trường, L. B. Ngân, T. L. Q. Như, T. T. Cơ, Đ. D. Khánh, N. N. N. Thảo, T. Đ. Tường, và D. X. Chữ, "Nghiên cứu chức năng bảo vệ gan của cao chiết nấm Vân Chi đỏ (Pycnoporus sanguineus)," Tạp chí Y Dược học Cần Thơ, số 69, pp. 177-184, 2023.',
        '[5] Đ. B. Trân, N. T. N. Vân, Đ. D. Khánh, D. T. Ngân, Đ. T. T. Mai, P. T. Toàn, L. N. Y. Linh, C. Y. Linh, T. Đ. Tường, và D. X. Chữ, "Đánh giá tác dụng chống oxy hóa in vitro của cao chuẩn hóa quả thể nấm Vân Chi đỏ (Pycnoporus sanguineus MH225776)," Tạp chí Y Dược học Cần Thơ, số 79, pp. 142-149, 2024. DOI: 10.58490/ctump.2024i79.2941.',
        '[6] T. H. Đạt, V. T. M. Thư, N. V. Luân, T. Đ. Tường, N. T. N. Vân, và D. X. Chữ, "Nghiên cứu tác dụng bảo vệ gan của cao chuẩn hóa chứa nhóm phenolic từ nấm Vân Chi đỏ (Pycnoporus sanguineus) trên chuột nhắt trắng," Tạp chí Y Dược học Cần Thơ, số 82, pp. 19-25, 2024. DOI: 10.58490/ctump.2024i82.3144.',
        '[7] C. T. K. Tươi, N. T. N. Vân, D. T. Ngân, T. Đ. Tường, Đ. T. T. Liêm, P. L. T. Trúc, L. N. Ngà, và T. T. M. Nương, "Xây dựng quy trình chiết xuất cao giàu triterpenoid từ nấm Vân Chi đỏ (Pycnoporus sanguineus)," Tạp chí Y Dược học Cần Thơ, số 92, pp. 98-105, 2025. DOI: 10.58490/ctump.2025i92.3905.',
        '[8] T. T. Hương, "Ứng dụng mô hình học máy Faster R-CNN phát hiện nấm ăn được và không ăn được," Tạp chí Khoa học Đại học Thủ Dầu Một, số 5(72), pp. 27-37, 2024.',
        '[9] N. Q. Nhựt và D. T. K. Chi, "Nhận dạng hình ảnh nấm dựa trên mô hình học sâu EfficientNetV2-S," Thu Dau Mot University Journal of Science, vol. 82, no. 3, pp. 206-216, 2026. DOI: 10.37550/tdmu.EJS/V2026.03.763.',
        '[10] M. H. Ahmad, S. R. Sohag, S. Bormon, H. R. Shishir, and S. H. Antar, "AI-driven mycology: transfer learning for automated mushroom species identification," in Proceedings of IEEE International Conference on Computing, Applications and Systems (COMPAS), 2024, pp. 1-9. DOI: 10.1109/COMPAS63459.2024.10796621.',
        '[11] J. M. Kerta, A. H. Rangkuti, S. L. Lau, A. Kurniawan, M. Gabriela, and A. Tandianto, "Improving accuracy in deep learning-based mushroom image classification through optimal use of classification techniques," JOIV: International Journal on Informatics Visualization, vol. 9, no. 3, pp. 1298-1309, 2025. DOI: 10.30630/joiv.9.3.2820.',
        '[12] I. M. I\'tisyam, R. N. Wijaya, and R. Pradila, "Implementation of Deep Learning for Classification of Mushroom Using the CNN Algorithm," International Journal of Informatics and Computation, vol. 5, no. 1, pp. 1-9, 2023. DOI: 10.35842/ijicom.v5i1.42.',
        '[13] M. W. Ketwongsa, "Comparing different of deep learning models for classification mushroom morphology," Master\'s thesis, Computer Science, Graduate School, Khon Kaen University, Thailand, 2022.',
        '[14] Y. Zhang et al., "Mushroom-YOLO: A deep learning-based method for shiitake mushroom growth recognition," Computers and Electronics in Agriculture, vol. 211, p. 108000, 2023. DOI: 10.1016/j.compag.2023.108000.',
        '[15] H. Wang et al., "MYOLO: A lightweight and efficient network for fresh shiitake mushroom detection," Agronomy, vol. 14, no. 2, p. 280, 2024. DOI: 10.3390/agronomy14020280.',
        '[16] C. Lu et al., "CNN-based localization and growth measurement system for greenhouse mushrooms," Smart Agricultural Technology, vol. 5, p. 100100, 2023. DOI: 10.1016/j.atech.2023.100100.'
    ]
    
    for ref in danh_muc_refs:
        p_new = cell.add_paragraph()
        run = p_new.add_run(ref)
        thiet_lap_font_run(run, font_name="Times New Roman", size_pt=13, bold=False)
        
    print(f"Số lượng paragraph sau khi chèn 16 tài liệu tham khảo mới: {len(cell.paragraphs)}")
    
    # --- BƯỚC 4: RÀ SOÁT VÀ LOẠI BỎ TỪ KHÓA NHẠY CẢM "CÀ CHUA" ---
    so_lan_thay_the = ra_soat_va_thay_the_ca_chua(doc)
    print(f"Đã rà soát xong. Tổng số từ nhạy cảm phát hiện và thay thế: {so_lan_thay_the}")
    
    # --- BƯỚC 5: GHI ĐÈ NGUYÊN TỬ (ATOMIC WRITE) ---
    doc.save(file_tam)
    try:
        if os.path.exists(file_goc):
            os.remove(file_goc)
        os.rename(file_tam, file_goc)
        print("Cập nhật file Word thành công và an toàn bằng ghi đè nguyên tử!")
    except Exception as e:
        print(f"Lỗi khi thực hiện ghi đè nguyên tử: {str(e)}")
        if os.path.exists(file_tam):
            os.remove(file_tam)

if __name__ == "__main__":
    thuc_thi_chinh_sua()
```

### 4.2. Nhật ký xác minh chi tiết (`D:\IOT_NDNAM\verify_result.txt`)

```text
=== KẾT QUẢ XÁC MINH FILE WORD SAU CHỈNH SỬA ===
[THÀNH CÔNG] Đã rà soát toàn bộ tài liệu: KHÔNG phát hiện bất kỳ vết tích nào của cà chua/tomato.

--- KIỂM TRA CẤU TRÚC BẢNG BIỂU ---
Tổng số bảng biểu: 2
Bảng 0: 41 hàng x 16 cột
Bảng 1: 4 hàng x 2 cột

--- KIỂM TRA CHI TIẾT Ô MỤC 10 (BẢNG 0, HÀNG 18, CỘT 0) ---
Số lượng đoạn văn trong ô: 25 (Kỳ vọng: 25)
Paragraph 0 (độ dài 83):
  Nội dung: 10.  TỔNG QUAN TÌNH HÌNH NGHIÊN CỨU THUỘC LĨNH VỰC CỦA ĐỀ TÀI Ở TRONG VÀ NGOÀI NƯỚC...
  Fonts phát hiện: ['Times New Roman'], Sizes phát hiện: [13.0]
Paragraph 1 (độ dài 16):
  Nội dung: 10.1. Trong nước...
  Fonts phát hiện: ['Times New Roman'], Sizes phát hiện: [13.0]
Paragraph 2 (độ dài 2505):
  Nội dung: 	Trong những năm gần đây, việc ứng dụng trí tuệ nhân tạo và thị giác máy tính trong nông nghiệp thông minh tại Việt Nam ...
  Fonts phát hiện: ['Times New Roman'], Sizes phát hiện: [13.0]
Paragraph 3 (độ dài 486):
  Nội dung: 	Tuy nhiên, việc giám sát sinh trưởng nấm Vân Chi đỏ hiện nay vẫn phụ thuộc hoàn toàn vào phương pháp thủ công, tốn nhiề...
  Fonts phát hiện: ['Times New Roman'], Sizes phát hiện: [13.0]
Paragraph 4 (độ dài 16):
  Nội dung: 10.2. Ngoài nước...
  Fonts phát hiện: ['Times New Roman'], Sizes phát hiện: [13.0]
Paragraph 5 (độ dài 996):
  Nội dung: 	Trên thế giới, việc ứng dụng AI và học sâu trong giám sát và phân loại nấm đã được nghiên cứu đa dạng từ phát hiện đối ...
  Fonts phát hiện: ['Times New Roman'], Sizes phát hiện: [13.0]
Paragraph 6 (độ dài 507):
  Nội dung: 	Kết hợp với các nghiên cứu công nghệ phát hiện đối tượng, các mô hình như 'Mushroom-YOLO' [14] cải tiến từ YOLOv5 hay '...
  Fonts phát hiện: ['Times New Roman'], Sizes phát hiện: [13.0]
Paragraph 7 (độ dài 294):
  Nội dung: 	Tổng quan lại, việc kết hợp giữa các mô hình học sâu nhận dạng hình ảnh nấm (như EfficientNetV2-S, Faster R-CNN, YOLOv8...
  Fonts phát hiện: ['Times New Roman'], Sizes phát hiện: [13.0]
Paragraph 8 (độ dài 37):
  Nội dung: Tài liệu tham khảo (Tiêu chuẩn IEEE):...
  Fonts phát hiện: ['Times New Roman'], Sizes phát hiện: [13.0]
Paragraph 9 (độ dài 321):
  Nội dung: [1] T. Đ. Tường, D. X. Chữ, V. T. T. Duyên, và B. T. M. Diệu, "Hiệu quả của thay thế mùn cưa cây cao su bằng vỏ tràm tro...
  Fonts phát hiện: ['Times New Roman'], Sizes phát hiện: [13.0]
Paragraph 10 (độ dài 248):
  Nội dung: [2] T. D. Tuong, P. H. T. Nguyen, and P. Van Hiep, "Antibacterial activity of fruiting body extracts from Pycnoporus san...
  Fonts phát hiện: ['Times New Roman'], Sizes phát hiện: [13.0]
Paragraph 11 (độ dài 237):
  Nội dung: [3] V. T. M. Thư, T. Đ. Tường, N. T. N. Vân, và D. X. Chữ, "Nghiên cứu tác dụng bảo vệ gan của cao chiết nấm Vân Chi đỏ ...
  Fonts phát hiện: ['Times New Roman'], Sizes phát hiện: [13.0]
Paragraph 12 (độ dài 250):
  Nội dung: [4] L. N. Trường, L. B. Ngân, T. L. Q. Như, T. T. Cơ, Đ. D. Khánh, N. N. N. Thảo, T. Đ. Tường, và D. X. Chữ, "Nghiên cứu...
  Fonts phát hiện: ['Times New Roman'], Sizes phát hiện: [13.0]
Paragraph 13 (độ dài 340):
  Nội dung: [5] Đ. B. Trân, N. T. N. Vân, Đ. D. Khánh, D. T. Ngân, Đ. T. T. Mai, P. T. Toàn, L. N. Y. Linh, C. Y. Linh, T. Đ. Tường,...
  Fonts phát hiện: ['Times New Roman'], Sizes phát hiện: [13.0]
Paragraph 14 (độ dài 302):
  Nội dung: [6] T. H. Đạt, V. T. M. Thư, N. V. Luân, T. Đ. Tường, N. T. N. Vân, và D. X. Chữ, "Nghiên cứu tác dụng bảo vệ gan của ca...
  Fonts phát hiện: ['Times New Roman'], Sizes phát hiện: [13.0]
Paragraph 15 (độ dài 301):
  Nội dung: [7] C. T. K. Tươi, N. T. N. Vân, D. T. Ngân, T. Đ. Tường, Đ. T. T. Liêm, P. L. T. Trúc, L. N. Ngà, và T. T. M. Nương, "X...
  Fonts phát hiện: ['Times New Roman'], Sizes phát hiện: [13.0]
Paragraph 16 (độ dài 161):
  Nội dung: [8] T. T. Hương, "Ứng dụng mô hình học máy Faster R-CNN phát hiện nấm ăn được và không ăn được," Tạp chí Khoa học Đại họ...
  Fonts phát hiện: ['Times New Roman'], Sizes phát hiện: [13.0]
Paragraph 17 (độ dài 214):
  Nội dung: [9] N. Q. Nhựt và D. T. K. Chi, "Nhận dạng hình ảnh nấm dựa trên mô hình học sâu EfficientNetV2-S," Thu Dau Mot Universi...
  Fonts phát hiện: ['Times New Roman'], Sizes phát hiện: [13.0]
Paragraph 18 (độ dài 312):
  Nội dung: [10] M. H. Ahmad, S. R. Sohag, S. Bormon, H. R. Shishir, and S. H. Antar, "AI-driven mycology: transfer learning for aut...
  Fonts phát hiện: ['Times New Roman'], Sizes phát hiện: [13.0]
Paragraph 19 (độ dài 336):
  Nội dung: [11] J. M. Kerta, A. H. Rangkuti, S. L. Lau, A. Kurniawan, M. Gabriela, and A. Tandianto, "Improving accuracy in deep le...
  Fonts phát hiện: ['Times New Roman'], Sizes phát hiện: [13.0]
Paragraph 20 (độ dài 254):
  Nội dung: [12] I. M. I'tisyam, R. N. Wijaya, and R. Pradila, "Implementation of Deep Learning for Classification of Mushroom Using...
  Fonts phát hiện: ['Times New Roman'], Sizes phát hiện: [13.0]
Paragraph 21 (độ dài 197):
  Nội dung: [13] M. W. Ketwongsa, "Comparing different of deep learning models for classification mushroom morphology," Master's the...
  Fonts phát hiện: ['Times New Roman'], Sizes phát hiện: [13.0]
Paragraph 22 (độ dài 213):
  Nội dung: [14] Y. Zhang et al., "Mushroom-YOLO: A deep learning-based method for shiitake mushroom growth recognition," Computers ...
  Fonts phát hiện: ['Times New Roman'], Sizes phát hiện: [13.0]
Paragraph 23 (độ dài 175):
  Nội dung: [15] H. Wang et al., "MYOLO: A lightweight and efficient network for fresh shiitake mushroom detection," Agronomy, vol. ...
  Fonts phát hiện: ['Times New Roman'], Sizes phát hiện: [13.0]
Paragraph 24 (độ dài 189):
  Nội dung: [16] C. Lu et al., "CNN-based localization and growth measurement system for greenhouse mushrooms," Smart Agricultural T...
  Fonts phát hiện: ['Times New Roman'], Sizes phát hiện: [13.0]
```

---

## 5. VERIFICATION METHOD (PHƯƠNG PHÁP XÁC MINH)

Để độc lập kiểm chứng kết quả thực thi của Worker, Project Orchestrator có thể làm như sau:

1. **Xác minh nội dung file Word**:
   Mở trực tiếp file Word `1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx` bằng Microsoft Word hoặc WPS Office và di chuyển đến ô bảng chứa mục 10 để xem các đoạn văn chèn mới cũng như danh sách 16 tài liệu tham khảo chuẩn IEEE mới.
   
2. **Chạy lại script xác minh tự động**:
   Thực thi lệnh Python sau tại terminal:
   ```bash
   python D:\IOT_NDNAM\verify_doc.py
   ```
   Sau đó mở file `verify_result.txt` để xem chi tiết kết quả rà soát từ khóa cà chua và định dạng font chữ của tất cả các đoạn văn trong ô mục 10.
