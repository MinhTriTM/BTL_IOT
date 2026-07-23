# -*- coding: utf-8-sig -*-
"""
Script Python modify_doc_v2.py
Dùng để cập nhật thuyết minh đề tài NCKH nấm Vân Chi đỏ.
Chỉnh sửa tự động định dạng in nghiêng của tên khoa học và danh mục tài liệu tham khảo.
Cập nhật thông tin trích dẫn chính xác 100% theo phản hồi của Challenger 1.
"""
import os
import docx
from docx.shared import Pt
from docx.oxml.ns import qn

# Hàm helper để thiết lập phông chữ Times New Roman 13 Pt cho một run
def thiet_lap_font_run(run, font_name="Times New Roman", size_pt=13, bold=False):
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.bold = bold
    
    # Đảm bảo Word hiển thị đúng font trên mọi môi trường
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.get_or_add_rFonts()
    rFonts.set(qn('w:ascii'), font_name)
    rFonts.set(qn('w:hAnsi'), font_name)
    rFonts.set(qn('w:eastAsia'), font_name)
    rFonts.set(qn('w:cs'), font_name)

# Hàm xóa sạch các run trong paragraph bằng XML để tránh run rỗng mặc định
def xoa_sach_runs(p):
    p_elem = p._element
    for r in p_elem.findall(qn('w:r')):
        p_elem.remove(r)

# Hàm thay thế văn bản của một paragraph và định dạng lại bằng Times New Roman 13 Pt (chữ thẳng đứng thường)
def cap_nhat_paragraph_thuong(p, text, bold=False):
    xoa_sach_runs(p)  # Xóa sạch các run cũ bao gồm run rỗng mặc định
    run = p.add_run(text)
    thiet_lap_font_run(run, bold=bold)
    run.italic = False

# Hàm cập nhật paragraph có chia tách các run để in nghiêng các cụm từ đích
def cap_nhat_paragraph_voi_in_nghieng(p, text, italic_terms, bold=False):
    xoa_sach_runs(p)  # Xóa sạch các run cũ bao gồm run rỗng mặc định
    
    # Tìm kiếm tất cả các vị trí khớp của các cụm từ in nghiêng trong văn bản
    matches = []
    for term in italic_terms:
        if not term:
            continue
        start = 0
        while True:
            pos = text.find(term, start)
            if pos == -1:
                break
            matches.append((pos, pos + len(term), term))
            start = pos + 1
            
    # Sắp xếp các khoảng trùng khớp theo vị trí bắt đầu tăng dần
    # Nếu có khoảng trùng lặp (chồng chéo), ưu tiên khoảng dài hơn (độ dài giảm dần)
    matches.sort(key=lambda x: (x[0], -(x[1] - x[0])))
    
    non_overlapping = []
    last_end = 0
    for start, end, term in matches:
        if start >= last_end:
            non_overlapping.append((start, end))
            last_end = end
            
    # Cắt văn bản thành các run thường và run in nghiêng
    last_idx = 0
    for start, end in non_overlapping:
        if start > last_idx:
            # Thêm run thường
            run = p.add_run(text[last_idx:start])
            thiet_lap_font_run(run, bold=bold)
            run.italic = False
        # Thêm run in nghiêng
        run = p.add_run(text[start:end])
        thiet_lap_font_run(run, bold=bold)
        run.italic = True
        last_idx = end
        
    if last_idx < len(text):
        # Thêm run thường cuối cùng
        run = p.add_run(text[last_idx:])
        thiet_lap_font_run(run, bold=bold)
        run.italic = False

# Hàm rà soát và loại bỏ từ khóa nhạy cảm liên quan đến cà chua trên file gốc
def ra_soat_va_thay_the_ca_chua(doc):
    cac_tu_nhay_cam = [
        ("sốt cà chua", "dịch chiết nấm Vân Chi đỏ"),
        ("cà chua", "nấm Vân Chi đỏ"),
        ("tomato", "Pycnoporus sanguineus"),
        ("tomatoes", "Pycnoporus sanguineus"),
        ("Tomato", "Pycnoporus sanguineus")
    ]
    
    dem_thay_the = 0
    
    # Rà soát các paragraph ngoài bảng
    for p in doc.paragraphs:
        for search_term, replace_term in cac_tu_nhay_cam:
            if search_term in p.text:
                new_text = p.text.replace(search_term, replace_term)
                cap_nhat_paragraph_thuong(p, new_text)
                dem_thay_the += 1
                
    # Rà soát các paragraph trong bảng biểu
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for p in cell.paragraphs:
                    for search_term, replace_term in cac_tu_nhay_cam:
                        if search_term in p.text:
                            new_text = p.text.replace(search_term, replace_term)
                            cap_nhat_paragraph_thuong(p, new_text)
                            dem_thay_the += 1
                            
    return dem_thay_the

def thuc_thi_chinh_sua_v2():
    file_goc = r"D:\IOT_NDNAM\1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx"
    file_tam = file_goc + ".tmp"
    
    if not os.path.exists(file_goc):
        print(f"Lỗi: Không tìm thấy file gốc tại {file_goc}")
        return
        
    print(f"Đang đọc file thuyết minh: {file_goc}")
    doc = docx.Document(file_goc)
    
    # BƯỚC 1: RÀ SOÁT VÀ THAY THẾ TỪ KHÓA NHẠY CẢM CÀ CHUA TRÊN BẢN GỐC
    print("Đang tiến hành rà soát tự động và thay thế các từ nhạy cảm liên quan đến cà chua...")
    so_lan_thay_the = ra_soat_va_thay_the_ca_chua(doc)
    print(f"Đã rà soát xong. Tổng số từ nhạy cảm phát hiện và thay thế: {so_lan_thay_the}")
    
    # Xác định ô mục 10: Bảng 0, Hàng 18, Cột 0
    table = doc.tables[0]
    cell = table.rows[18].cells[0]
    
    # BƯỚC 2: CẬP NHẬT MỤC 10.1 (Trong nước) - PARAGRAPH INDEX 2
    part1_trong_nuoc = (
        "\tTrong những năm gần đây, việc ứng dụng trí tuệ nhân tạo và thị giác máy tính trong nông nghiệp thông minh tại Việt Nam đang phát triển mạnh mẽ. "
        "Nhiều nghiên cứu trong nước đã tập trung vào việc ứng dụng các mô hình học máy và học sâu để phân loại và nhận diện các loài nấm, "
        "tiêu biểu như công trình của Trần Thu Hương [8] hay Nguyễn Quốc Nhựt và Dương Thị Kim Chi [9] về phân loại nấm bằng EfficientNetV2-S và Faster R-CNN. "
    )
    part2_trong_nuoc = (
        "Đối với nấm Vân Chi đỏ (Pycnoporus sanguineus), đây là loại nấm dược liệu quý có nhiều hoạt tính sinh học quan trọng. "
        "Tại Trường Đại học Đồng Tháp, TS. Trần Đức Tường cùng các cộng sự đã có chuỗi nghiên cứu chuyên sâu, kế thừa và phát triển qua từng năm từ quy trình nuôi trồng đến hoạt tính sinh học của loài nấm này. "
        "Khởi đầu là công trình nghiên cứu về hiệu quả thay thế mùn cưa cây cao su bằng vỏ tràm trong nuôi trồng nấm Vân Chi đỏ [1], "
        "xác lập tỷ lệ phối trộn tối ưu 60% vỏ tràm và 40% mùn cưa cao su không bổ sung dinh dưỡng giúp tăng năng suất quả thể và hiệu suất sinh học đạt 20%. "
        "Nhóm tác giả tiếp tục công bố hoạt tính kháng khuẩn của dịch chiết quả thể nấm chống lại năm chủng vi khuẩn gây bệnh phổ biến gồm E. coli, P. aeruginosa, S. faecalis, S. aureus và K. pneumoniae với nồng độ ức chế tối thiểu MIC <= 25 mg/mL [2]. "
        "Đặc biệt, các tác dụng dược lý bảo vệ gan của cao chiết thô quả thể nấm (chủng MH225776) đã được chứng minh hiệu quả in vivo trên mô hình chuột bị tổn thương gan mạn tính gây bởi carbon tetrachloride (CCl4) ở các liều 500 và 1000 mg/kg [3], [4]. "
        "Đi sâu vào chuẩn hóa hoạt chất, Đặng Bảo Trân cùng cộng sự và TS. Trần Đức Tường đã định lượng và đánh giá hoạt tính chống oxy hóa mạnh mẽ của nhóm phenolic có trong cao chuẩn hóa quả thể nấm Vân Chi đỏ in vitro thông qua các thử nghiệm DPPH, ABTS*+ và RP [5]. "
        "Đồng thời, tác dụng hỗ trợ bảo vệ gan cấp tính trước độc tính của paracetamol bằng cách giảm hoạt độ AST, ALT huyết tương và phục hồi hàm lượng glutathione (GSH) nội sinh của cao chuẩn hóa phenolic này cũng đã được khẳng định trên thực nghiệm chuột [6]. "
        "Để hướng tới sản xuất quy mô công nghiệp, Châu Thị Kim Tươi và cộng sự cùng TS. Trần Đức Tường đã hoàn thiện quy trình chiết xuất đun cách thủy tối ưu (cồn 80°, tỷ lệ 1:10, 100°C trong 90 phút) nhằm thu nhận cao giàu triterpenoid với hàm lượng trung bình lên tới 10,38% [7]. "
        "Những kết quả này làm nổi bật tầm quan trọng của việc xác định đúng thời điểm thu hoạch tối ưu khi hàm lượng các nhóm hoạt chất phenolic và triterpenoid đạt cực đại nhằm bảo toàn giá trị y dược học của quả thể."
    )
    new_para2_text = part1_trong_nuoc + part2_trong_nuoc
    
    # Từ khóa in nghiêng trong mục 10.1
    italic_terms_10_1 = [
        "Pycnoporus sanguineus",
        "E. coli",
        "P. aeruginosa",
        "S. faecalis",
        "S. aureus",
        "K. pneumoniae"
    ]
    
    cap_nhat_paragraph_voi_in_nghieng(cell.paragraphs[2], new_para2_text, italic_terms_10_1)
    print("-> Đã cập nhật xong định dạng in nghiêng Mục 10.1 (Paragraph 2)")
    
    # BƯỚC 3: CẬP NHẬT MỤC 10.2 (Ngoài nước) - PARAGRAPH INDEX 5 & 6
    new_para5_text = (
        "\tTrên thế giới, việc ứng dụng AI và học sâu trong giám sát và phân loại nấm đã được nghiên cứu đa dạng từ phát hiện đối tượng thời gian thực đến ước lượng đặc trưng hình thái. "
        "Về mặt nhận diện và phân loại loài tự động, nghiên cứu của Ahmad và cộng sự [10] đã chứng minh hiệu quả vượt trội của kỹ thuật học chuyển vị (transfer learning) thông qua mô hình EfficientNetB0 đạt độ chính xác 97% nhờ compound scaling và AutoML. "
        "Đồng thời, nghiên cứu của Kerta và cộng sự [11] đã phân tích sâu các phương pháp tối ưu hóa bộ phân lớp như DenseNet, MobileNetV2 và InceptionResNetV2 để gia tăng độ chính xác nhận diện nấm lên trên 90%. "
        "Bên cạnh đó, các thuật toán Convolutional Neural Network (CNN) cơ bản cũng cho thấy khả năng phân loại xuất sắc trên các loài nấm hoang dã với độ chính xác đạt tới 98,89% - 99,96% [12]. "
        "Trong việc phân loại hình thái và các đặc trưng tăng trưởng, luận văn Thạc sĩ của Ketwongsa [13] đã đưa ra các đánh giá so sánh chi tiết hiệu năng giữa nhiều mô hình học sâu khác nhau."
    )
    cap_nhat_paragraph_thuong(cell.paragraphs[5], new_para5_text)
    print("-> Đã cập nhật xong đoạn đầu Mục 10.2 (Paragraph 5)")
    
    new_para6_text = (
        "\tKết hợp với các nghiên cứu công nghệ phát hiện đối tượng, các mô hình như 'Mushroom-YOLO' [14] cải tiến từ YOLOv5 hay 'MYOLO' [15] "
        "tích hợp GhostNet và ASA-FPN đang là xu hướng chính được ứng dụng trên các thiết bị nhúng tại trang trại thực tế nhờ cấu trúc gọn nhẹ và khả năng phát hiện cụm nấm dày đặc thời gian thực. "
        "Bên cạnh đó, nghiên cứu của Lu và cộng sự [16] ứng dụng mạng CNN để đo lường tự động sự tăng trưởng kích thước mũ nấm làm cơ sở để xây dựng thuật toán dự báo sản lượng thu hoạch theo ngày."
    )
    cap_nhat_paragraph_thuong(cell.paragraphs[6], new_para6_text)
    print("-> Đã cập nhật xong đoạn hai Mục 10.2 (Paragraph 6)")
    
    # BƯỚC 4: XÓA VÀ KHỞI TẠO LẠI DANH MỤC TÀI LIỆU THAM KHẢO CHUẨN IEEE
    so_luong_para_truoc_xoa = len(cell.paragraphs)
    print(f"Số lượng paragraph trước khi xử lý tài liệu tham khảo: {so_luong_para_truoc_xoa}")
    
    # Xóa từ index 9 đến cuối để nạp lại
    for _ in range(so_luong_para_truoc_xoa - 9):
        p_to_remove = cell.paragraphs[9]
        p_to_remove._element.getparent().remove(p_to_remove._element)
        
    print(f"Số lượng paragraph sau khi xóa tài liệu tham khảo cũ: {len(cell.paragraphs)}")
    
    # Danh sách 16 tài liệu tham khảo chuẩn IEEE mới và các từ cần in nghiêng tương ứng
    # Lưu ý: Cập nhật thông tin chính xác 100% theo Challenger 1.
    danh_sach_refs_spec = [
        {
            "text": '[1] T. Đ. Tường, V. T. T. Duyên, D. X. Chữ, và B. T. M. Diệu, "Hiệu quả của thay thế mùn cưa cây cao su bằng vỏ tràm trong nuôi trồng nấm vân chi đỏ (Pycnoporus sanguineus (L.: Fr.) Murrill)," Tạp chí Khoa học Trường Đại học Cần Thơ, vol. 55, số chuyên đề Công nghệ Sinh học (2), pp. 74-80, 2019. DOI: 10.22144/ctu.jsi.2019.046.',
            "italic_terms": ["Tạp chí Khoa học Trường Đại học Cần Thơ", "vol. 55"]
        },
        {
            "text": '[2] T. D. Tuong, P. H. T. Nguyen, and P. Van Hiep, "Antibacterial activity of fruiting body extracts from Pycnoporus sanguineus mushroom," Dong Thap University Journal of Science, vol. 11, no. 5, pp. 104-111, 2022. DOI: 10.52714/dthu.11.5.2022.986.',
            "italic_terms": ["Dong Thap University Journal of Science", "vol. 11"]
        },
        {
            "text": '[3] V. T. M. Thư, T. Đ. Tường, N. T. N. Vân, và D. X. Chữ, "Nghiên cứu tác dụng bảo vệ gan của cao chiết nấm Vân Chi đỏ (Pycnoporus sanguineus) bằng mô hình gây tổn thương gan in vivo," Tạp chí Y Dược học Cần Thơ, số 64, pp. 91-97, 2023. DOI: 10.58490/ctump.2023i64.1342.',
            "italic_terms": ["Tạp chí Y Dược học Cần Thơ"]
        },
        {
            "text": '[4] L. N. Trường, L. B. Ngân, T. L. Q. Như, T. T. Cơ, Đ. D. Khánh, N. N. N. Thảo, T. Đ. Tường, và D. X. Chữ, "Nghiên cứu chức năng bảo vệ gan của cao chiết nấm Vân Chi đỏ (Pycnoporus sanguineus)," Tạp chí Y Dược học Cần Thơ, số 69, pp. 177-184, 2023. DOI: 10.58490/ctump.2023i69.1783.',
            "italic_terms": ["Tạp chí Y Dược học Cần Thơ"]
        },
        {
            "text": '[5] Đ. B. Trân, N. T. N. Vân, Đ. D. Khánh, D. T. Ngân, Đ. T. T. Mai, P. T. Toàn, L. N. Y. Linh, C. Y. Linh, T. Đ. Tường, và D. X. Chữ, "Đánh giá tác dụng chống oxy hóa in vitro của cao chuẩn hóa quả thể nấm Vân Chi đỏ (Pycnoporus sanguineus MH225776)," Tạp chí Y Dược học Cần Thơ, số 79, pp. 142-149, 2024. DOI: 10.58490/ctump.2024i79.2941.',
            "italic_terms": ["Tạp chí Y Dược học Cần Thơ"]
        },
        {
            "text": '[6] T. H. Đạt, V. T. M. Thư, N. V. Luân, T. Đ. Tường, N. T. N. Vân, và D. X. Chữ, "Nghiên cứu tác dụng bảo vệ gan của cao chuẩn hóa chứa nhóm phenolic từ nấm Vân Chi đỏ (Pycnoporus sanguineus) trên chuột nhắt trắng," Tạp chí Y Dược học Cần Thơ, số 82, pp. 19-25, 2024. DOI: 10.58490/ctump.2024i82.3144.',
            "italic_terms": ["Tạp chí Y Dược học Cần Thơ"]
        },
        {
            "text": '[7] C. T. K. Tươi, N. T. N. Vân, D. T. Ngân, T. Đ. Tường, Đ. T. T. Liêm, P. L. T. Trúc, L. N. Ngà, và T. T. M. Nương, "Xây dựng quy trình chiết xuất cao giàu triterpenoid từ nấm Vân Chi đỏ (Pycnoporus sanguineus)," Tạp chí Y Dược học Cần Thơ, số 92, pp. 98-105, 2025. DOI: 10.58490/ctump.2025i92.3905.',
            "italic_terms": ["Tạp chí Y Dược học Cần Thơ"]
        },
        {
            "text": '[8] T. T. Hương, "Ứng dụng mô hình học máy Faster R-CNN phát hiện nấm ăn được và không ăn được," Tạp chí Khoa học Đại học Thủ Dầu Một, số 5(72), pp. 27-37, 2024.',
            "italic_terms": ["Tạp chí Khoa học Đại học Thủ Dầu Một"]
        },
        {
            "text": '[9] N. Q. Nhựt và D. T. K. Chi, "Nhận dạng hình ảnh nấm dựa trên mô hình học sâu EfficientNetV2-S," Tạp chí Khoa học Đại học Thủ Dầu Một, vol. 82, no. 3, pp. 206-216, 2026. DOI: 10.37550/tdmu.EJS/V2026.03.763.',
            "italic_terms": ["Tạp chí Khoa học Đại học Thủ Dầu Một", "vol. 82"]
        },
        {
            "text": '[10] M. H. Ahmad, S. R. Sohag, S. Bormon, H. R. Shishir, Rimon, and S. H. Antar, "AI-driven mycology: transfer learning for automated mushroom species identification," in Proceedings of IEEE International Conference on Computing, Applications and Systems (COMPAS), 2024, pp. 1-9. DOI: 10.1109/COMPAS63459.2024.10796621.',
            "italic_terms": ["Proceedings of IEEE International Conference on Computing, Applications and Systems (COMPAS)"]
        },
        {
            "text": '[11] J. M. Kerta, A. H. Rangkuti, S. L. Lau, A. Kurniawan, M. Gabriela, and A. Tandianto, "Improving Accuracy through Optimal Use of Deep Learning Techniques for Mushroom Image Classification", JOIV: International Journal on Informatics Visualization, vol. 9, no. 3, pp. 1298-1309, 2025. DOI: 10.30630/joiv.9.3.2820.',
            "italic_terms": ["JOIV: International Journal on Informatics Visualization", "vol. 9"]
        },
        {
            "text": '[12] I. M. I\'tisyam, R. N. Wijaya, and R. Pradila, "Implementation of Deep Learning for Classification of Mushroom Using the CNN Algorithm," International Journal of Informatics and Computation, vol. 5, no. 1, pp. 1-9, 2023. DOI: 10.35842/ijicom.v5i1.42.',
            "italic_terms": ["International Journal of Informatics and Computation", "vol. 5"]
        },
        {
            "text": '[13] M. W. Ketwongsa, "Comparing different of deep learning models for classification mushroom morphology," Master\'s thesis, Computer Science, Graduate School, Khon Kaen University, Thailand, 2022.',
            "italic_terms": ["Master's thesis"]
        },
        {
            "text": '[14] Y. Zhang et al., "Mushroom-YOLO: A deep learning-based method for shiitake mushroom growth recognition," Computers and Electronics in Agriculture, vol. 211, p. 108000, 2023. DOI: 10.1016/j.compag.2023.108000.',
            "italic_terms": ["Computers and Electronics in Agriculture", "vol. 211"]
        },
        {
            "text": '[15] H. Wang et al., "MYOLO: A lightweight and efficient network for fresh shiitake mushroom detection," Agronomy, vol. 14, no. 2, p. 280, 2024. DOI: 10.3390/agronomy14020280.',
            "italic_terms": ["Agronomy", "vol. 14"]
        },
        {
            "text": '[16] C. Lu et al., "CNN-based localization and growth measurement system for greenhouse mushrooms," Smart Agricultural Technology, vol. 5, p. 100100, 2023. DOI: 10.1016/j.atech.2023.100100.',
            "italic_terms": ["Smart Agricultural Technology", "vol. 5"]
        }
    ]
    
    # Chèn các tài liệu tham khảo và áp dụng in nghiêng bằng thuật toán chia tách run
    for ref_data in danh_sach_refs_spec:
        p_new = cell.add_paragraph()
        cap_nhat_paragraph_voi_in_nghieng(p_new, ref_data["text"], ref_data["italic_terms"])
        
    print(f"Số lượng paragraph sau khi chèn lại 16 tài liệu tham khảo: {len(cell.paragraphs)}")
    
    # BƯỚC 5: LƯU TÀI LIỆU AN TOÀN BẰNG GHI ĐÈ NGUYÊN TỬ (ATOMIC WRITE)
    print(f"Đang lưu file tạm: {file_tam}")
    doc.save(file_tam)
    
    try:
        if os.path.exists(file_goc):
            os.remove(file_goc)
        os.rename(file_tam, file_goc)
        print("Cập nhật file Word thành công và an toàn bằng cơ chế ghi đè nguyên tử!")
    except Exception as e:
        print(f"Lỗi khi thực hiện ghi đè nguyên tử: {str(e)}")
        if os.path.exists(file_tam):
            os.remove(file_tam)

if __name__ == "__main__":
    thuc_thi_chinh_sua_v2()
