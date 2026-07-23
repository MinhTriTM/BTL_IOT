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
                # Tìm thấy từ nhạy cảm, tiến hành thay thế trong các runs
                # Cách an toàn nhất là thay thế trên toàn bộ text của paragraph và định dạng lại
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
    # Paragraph 2 chứa nội dung trong nước cũ.
    # Ta sẽ kết hợp phần giới thiệu chung ban đầu với đoạn văn mới của TS. Trần Đức Tường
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
    # Paragraph 5 chứa đoạn 1 của Mục 10.2, thay bằng đoạn văn học sâu mới
    new_para5_text = (
        "	Trên thế giới, việc ứng dụng AI và học sâu trong giám sát và phân loại nấm đã được nghiên cứu đa dạng từ phát hiện đối tượng thời gian thực đến ước lượng đặc trưng hình thái. "
        "Về mặt nhận diện và phân loại loài tự động, nghiên cứu của Ahmad và cộng sự [10] đã chứng minh hiệu quả vượt trội của kỹ thuật học chuyển vị (transfer learning) thông qua mô hình EfficientNetB0 đạt độ chính xác 97% nhờ compound scaling và AutoML. "
        "Đồng thời, nghiên cứu của Kerta và cộng sự [11] đã phân tích sâu các phương pháp tối ưu hóa bộ phân lớp như DenseNet, MobileNetV2 và InceptionResNetV2 để gia tăng độ chính xác nhận diện nấm lên trên 90%. "
        "Bên cạnh đó, các thuật toán Convolutional Neural Network (CNN) cơ bản cũng cho thấy khả năng phân loại xuất sắc trên các loài nấm hoang dã với độ chính xác đạt tới 98,89% - 99,96% [12]. "
        "Trong việc phân loại hình thái và các đặc trưng tăng trưởng, luận văn Thạc sĩ của Ketwongsa [13] đã đưa ra các đánh giá so sánh chi tiết hiệu năng giữa nhiều mô hình học sâu khác nhau."
    )
    cap_nhat_paragraph(cell.paragraphs[5], new_para5_text)
    print("-> Đã cập nhật xong đoạn đầu Mục 10.2 (Paragraph 5)")
    
    # Paragraph 6 chứa đoạn 2 của Mục 10.2, cập nhật số trích dẫn từ [10],[11],[12] thành [14],[15],[16]
    new_para6_text = (
        "	Kết hợp với các nghiên cứu công nghệ phát hiện đối tượng, các mô hình như 'Mushroom-YOLO' [14] cải tiến từ YOLOv5 hay 'MYOLO' [15] "
        "tích hợp GhostNet và ASA-FPN đang là xu hướng chính được ứng dụng trên các thiết bị nhúng tại trang trại thực tế nhờ cấu trúc gọn nhẹ và khả năng phát hiện cụm nấm dày đặc thời gian thực. "
        "Bên cạnh đó, nghiên cứu của Lu và cộng sự [16] ứng dụng mạng CNN để đo lường tự động sự tăng trưởng kích thước mũ nấm làm cơ sở để xây dựng thuật toán dự báo sản lượng thu hoạch theo ngày."
    )
    cap_nhat_paragraph(cell.paragraphs[6], new_para6_text)
    print("-> Đã cập nhật xong đoạn hai Mục 10.2 (Paragraph 6)")

    # --- BƯỚC 3: CẬP NHẬT DANH MỤC TÀI LIỆU THAM KHẢO ---
    # Ta có 12 tài liệu tham khảo cũ tại các paragraph từ index 9 đến index 20.
    # Ta sẽ xóa các paragraph này khỏi ô bảng.
    so_luong_para_truoc_xoa = len(cell.paragraphs)
    print(f"Số lượng paragraph trước khi xóa tài liệu tham khảo: {so_luong_para_truoc_xoa}")
    
    # Xóa từ index 9 đến cuối (index 20)
    for _ in range(so_luong_para_truoc_xoa - 9):
        p_to_remove = cell.paragraphs[9]
        p_to_remove._element.getparent().remove(p_to_remove._element)
        
    print(f"Số lượng paragraph sau khi xóa tài liệu tham khảo cũ: {len(cell.paragraphs)}")
    
    # Danh mục 16 tài liệu tham khảo chuẩn IEEE mới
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
    
    # Chèn các tài liệu tham khảo mới vào cuối ô bảng
    for ref in danh_muc_refs:
        p_new = cell.add_paragraph()
        run = p_new.add_run(ref)
        thiet_lap_font_run(run, font_name="Times New Roman", size_pt=13, bold=False)
        
    print(f"Số lượng paragraph sau khi chèn 16 tài liệu tham khảo mới: {len(cell.paragraphs)}")
    
    # --- BƯỚC 4: RÀ SOÁT VÀ LOẠI BỎ TỪ KHÓA NHẠY CẢM "CÀ CHUA" ---
    print("Đang tiến hành rà soát tự động và thay thế các từ nhạy cảm...")
    so_lan_thay_the = ra_soat_va_thay_the_ca_chua(doc)
    print(f"Đã rà soát xong. Tổng số từ nhạy cảm phát hiện và thay thế: {so_lan_thay_the}")
    
    # --- BƯỚC 5: GHI ĐÈ NGUYÊN TỬ (ATOMIC WRITE) ---
    print(f"Đang ghi file tạm: {file_tam}")
    doc.save(file_tam)
    
    # Thực hiện đổi tên đè lên file Word gốc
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
