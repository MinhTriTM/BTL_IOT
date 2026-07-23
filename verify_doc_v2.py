# -*- coding: utf-8-sig -*-
"""
Script Python verify_doc_v2.py
Dùng để xác minh tự động chất lượng định dạng và nội dung file Word thuyết minh đề tài NCKH nấm Vân Chi đỏ.
"""
import docx
from docx.oxml.ns import qn

def kiem_tra_phong_chu_run(run, font_name="Times New Roman", size_pt=13):
    # Lấy tên font từ thuộc tính của run hoặc từ XML rFonts
    run_font = run.font.name
    if not run_font:
        rPr = run._element.rPr
        if rPr is not None:
            rFonts = rPr.rFonts
            if rFonts is not None:
                run_font = rFonts.get(qn('w:ascii'))
                
    run_size = run.font.size.pt if run.font.size else None
    
    # Cho phép chấp nhận nếu font_name khớp và size khớp 13 Pt
    is_font_ok = (run_font == font_name)
    is_size_ok = (run_size == size_pt) if run_size is not None else True # Nếu không có size ở run, có thể thừa kế từ paragraph, nhưng ta ưu tiên run có thiết lập
    return run_font, run_size

def kiem_tra_in_nghieng_tu_khoa(p, term):
    # Xây dựng mảng thuộc tính in nghiêng cho từng ký tự trong paragraph
    char_italics = []
    for run in p.runs:
        is_italic = (run.italic is True)
        char_italics.extend([is_italic] * len(run.text))
        
    text = p.text
    pos = 0
    results = []
    
    while True:
        pos = text.find(term, pos)
        if pos == -1:
            break
            
        # Kiểm tra xem toàn bộ các ký tự của term có được in nghiêng hay không
        term_len = len(term)
        if pos + term_len <= len(char_italics):
            is_term_italic = all(char_italics[i] for i in range(pos, pos + term_len))
        else:
            is_term_italic = False
            
        results.append((pos, is_term_italic))
        pos += 1
        
    return results

def thuc_thi_xac_minh():
    doc_path = r"D:\IOT_NDNAM\1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx"
    doc = docx.Document(doc_path)
    
    output = []
    output.append("================ KẾT QUẢ XÁC MINH FILE WORD PHIÊN BẢN V2 ================")
    
    # 1. Rà soát từ khóa nhạy cảm
    output.append("\n1. KIỂM TRA TỪ KHÓA NHẠY CẢM:")
    cac_tu_nhay_cam = ["cà chua", "sốt cà chua", "tomato", "tomatoes"]
    phat_hien_nhay_cam = []
    
    for idx, p in enumerate(doc.paragraphs):
        for term in cac_tu_nhay_cam:
            if term in p.text.lower():
                phat_hien_nhay_cam.append(f"Paragraph ngoài bảng {idx}: '{p.text[:60]}...' (chứa '{term}')")
                
    for t_idx, table in enumerate(doc.tables):
        for r_idx, row in enumerate(table.rows):
            for c_idx, cell in enumerate(row.cells):
                for p_idx, p in enumerate(cell.paragraphs):
                    for term in cac_tu_nhay_cam:
                        if term in p.text.lower():
                            phat_hien_nhay_cam.append(f"Bảng {t_idx}, Hàng {r_idx}, Cột {c_idx}, Para {p_idx}: '{p.text[:60]}...' (chứa '{term}')")
                            
    if phat_hien_nhay_cam:
        output.append("  [THẤT BẠI] Phát hiện vết tích của từ khóa nhạy cảm:")
        for item in phat_hien_nhay_cam:
            output.append(f"    - {item}")
    else:
        output.append("  [THÀNH CÔNG] KHÔNG phát hiện bất kỳ vết tích nào của cà chua/tomato trong tài liệu.")
        
    # 2. Kiểm tra cấu trúc bảng biểu
    output.append("\n2. KIỂM TRA CẤU TRÚC BẢNG BIỂU:")
    expected_tables = [
        {"index": 0, "rows": 41, "cols": 16},
        {"index": 1, "rows": 4, "cols": 2}
    ]
    
    if len(doc.tables) != len(expected_tables):
        output.append(f"  [THẤT BẠI] Số lượng bảng không khớp. Thực tế: {len(doc.tables)}, Kỳ vọng: {len(expected_tables)}")
    else:
        tb_errors = []
        for et in expected_tables:
            table = doc.tables[et["index"]]
            actual_rows = len(table.rows)
            actual_cols = len(table.columns)
            
            # Kiểm tra độ đồng đều của cột trên từng hàng
            for r_idx, row in enumerate(table.rows):
                if len(row.cells) != et["cols"]:
                    tb_errors.append(f"Bảng {et['index']}, Hàng {r_idx} có số cột không đều: {len(row.cells)} cột (Kỳ vọng: {et['cols']})")
                    
            if actual_rows != et["rows"] or actual_cols != et["cols"]:
                tb_errors.append(f"Bảng {et['index']} kích thước thực tế {actual_rows}x{actual_cols} không khớp kỳ vọng {et['rows']}x{et['cols']}")
                
        if tb_errors:
            output.append("  [THẤT BẠI] Cấu trúc bảng biểu bị lỗi:")
            for err in tb_errors:
                output.append(f"    - {err}")
        else:
            output.append("  [THÀNH CÔNG] Cấu trúc bảng biểu được bảo toàn nguyên vẹn 100%.")
            
    # 3. Kiểm tra chi tiết ô mục 10
    output.append("\n3. KIỂM TRA CHI TIẾT Ô MỤC 10 (BẢNG 0, HÀNG 18, CỘT 0):")
    cell = doc.tables[0].rows[18].cells[0]
    output.append(f"  Số lượng đoạn văn trong ô: {len(cell.paragraphs)} (Kỳ vọng: 25)")
    
    # 3.1 Kiểm tra font chữ các đoạn văn mới (index 2, 5, 6 và 9 đến 24)
    para_indices_to_check = [2, 5, 6] + list(range(9, 25))
    font_errors = []
    
    for p_idx in para_indices_to_check:
        if p_idx >= len(cell.paragraphs):
            font_errors.append(f"Không tồn tại Paragraph {p_idx}")
            continue
            
        p = cell.paragraphs[p_idx]
        for r_idx, run in enumerate(p.runs):
            font_name, size = kiem_tra_phong_chu_run(run)
            # Cho phép kích thước None nếu thừa kế, nhưng tên font phải là Times New Roman
            if font_name != "Times New Roman" or (size is not None and size != 13.0):
                font_errors.append(f"Para {p_idx}, Run {r_idx} ('{run.text[:20]}...'): font={font_name}, size={size} (Kỳ vọng: Times New Roman, 13.0 Pt)")
                
    if font_errors:
        output.append("  [THẤT BẠI] Phát hiện lỗi định dạng phông chữ ở các đoạn văn sửa đổi:")
        for err in font_errors:
            output.append(f"    - {err}")
    else:
        output.append("  [THÀNH CÔNG] Toàn bộ các đoạn văn chỉnh sửa/thêm mới sử dụng đúng phông chữ Times New Roman 13 Pt.")
        
    # 4. Kiểm tra in nghiêng tên khoa học ở mục 10.1 (Paragraph 2)
    output.append("\n4. KIỂM TRA IN NGHIÊNG TÊN KHOA HỌC TRONG MỤC 10.1:")
    p2 = cell.paragraphs[2]
    terms_10_1 = ["Pycnoporus sanguineus", "E. coli", "P. aeruginosa", "S. faecalis", "S. aureus", "K. pneumoniae"]
    italic_errors_10_1 = []
    
    for term in terms_10_1:
        res = kiem_tra_in_nghieng_tu_khoa(p2, term)
        if not res:
            italic_errors_10_1.append(f"Không tìm thấy cụm từ '{term}' trong mục 10.1")
        else:
            for pos, is_italic in res:
                if not is_italic:
                    italic_errors_10_1.append(f"Cụm từ '{term}' tại vị trí {pos} CHƯA được in nghiêng")
                    
    if italic_errors_10_1:
        output.append("  [THẤT BẠI] Phát hiện lỗi in nghiêng trong mục 10.1:")
        for err in italic_errors_10_1:
            output.append(f"    - {err}")
    else:
        output.append("  [THÀNH CÔNG] Tất cả tên khoa học và chủng vi khuẩn trong mục 10.1 được in nghiêng chính xác.")
        
    # 5. Kiểm tra in nghiêng và thông tin trích dẫn trong danh mục tài liệu tham khảo (Paragraphs 9 đến 24)
    output.append("\n5. KIỂM TRA TÀI LIỆU THAM KHẢO CHUẨN IEEE:")
    italic_errors_refs = []
    citation_errors = []
    
    expected_refs_data = [
        {
            "idx": 9,
            "ref_num": "[1]",
            "expected_text": 'T. Đ. Tường, V. T. T. Duyên, D. X. Chữ, và B. T. M. Diệu',
            "expected_journal": 'Tạp chí Khoa học Trường Đại học Cần Thơ',
            "italic_terms": ["Tạp chí Khoa học Trường Đại học Cần Thơ", "vol. 55"]
        },
        {
            "idx": 10,
            "ref_num": "[2]",
            "expected_text": 'Dong Thap University Journal of Science',
            "expected_journal": 'Dong Thap University Journal of Science',
            "italic_terms": ["Dong Thap University Journal of Science", "vol. 11"]
        },
        {
            "idx": 11,
            "ref_num": "[3]",
            "expected_text": 'DOI: 10.58490/ctump.2023i64.1342',
            "expected_journal": 'Tạp chí Y Dược học Cần Thơ',
            "italic_terms": ["Tạp chí Y Dược học Cần Thơ"]
        },
        {
            "idx": 12,
            "ref_num": "[4]",
            "expected_text": 'DOI: 10.58490/ctump.2023i69.1783',
            "expected_journal": 'Tạp chí Y Dược học Cần Thơ',
            "italic_terms": ["Tạp chí Y Dược học Cần Thơ"]
        },
        {
            "idx": 17,
            "ref_num": "[9]",
            "expected_text": 'Tạp chí Khoa học Đại học Thủ Dầu Một',
            "expected_journal": 'Tạp chí Khoa học Đại học Thủ Dầu Một',
            "italic_terms": ["Tạp chí Khoa học Đại học Thủ Dầu Một", "vol. 82"]
        },
        {
            "idx": 18,
            "ref_num": "[10]",
            "expected_text": 'M. H. Ahmad, S. R. Sohag, S. Bormon, H. R. Shishir, Rimon, and S. H. Antar',
            "expected_journal": 'Proceedings of IEEE International Conference on Computing, Applications and Systems (COMPAS)',
            "italic_terms": ["Proceedings of IEEE International Conference on Computing, Applications and Systems (COMPAS)"]
        },
        {
            "idx": 19,
            "ref_num": "[11]",
            "expected_text": '"Improving Accuracy through Optimal Use of Deep Learning Techniques for Mushroom Image Classification"',
            "expected_journal": 'JOIV: International Journal on Informatics Visualization',
            "italic_terms": ["JOIV: International Journal on Informatics Visualization", "vol. 9"]
        },
        {
            "idx": 21,
            "ref_num": "[13]",
            "expected_text": 'Master\'s thesis',
            "expected_journal": 'Master\'s thesis',
            "italic_terms": ["Master's thesis"]
        }
    ]
    
    # Kiểm tra tất cả 16 tài liệu tham khảo có in nghiêng tạp chí/số tập tương ứng
    # Ta cũng kiểm tra sơ bộ các tài liệu tham khảo khác xem in nghiêng vol và tên tạp chí hay không
    ref_paragraphs = cell.paragraphs[9:25]
    
    for r_data in expected_refs_data:
        p_idx = r_data["idx"]
        p = cell.paragraphs[p_idx]
        
        # Kiểm tra nội dung văn bản có chứa phần chỉnh sửa không
        if r_data["expected_text"] not in p.text:
            citation_errors.append(f"Tài liệu {r_data['ref_num']}: Thiếu thông tin chỉnh sửa mong đợi '{r_data['expected_text']}'")
            
        # Kiểm tra in nghiêng các cụm từ đích
        for term in r_data["italic_terms"]:
            res = kiem_tra_in_nghieng_tu_khoa(p, term)
            if not res:
                italic_errors_refs.append(f"Tài liệu {r_data['ref_num']}: Không tìm thấy cụm từ '{term}'")
            else:
                for pos, is_italic in res:
                    if not is_italic:
                        italic_errors_refs.append(f"Tài liệu {r_data['ref_num']}: Cụm từ '{term}' tại vị trí {pos} CHƯA được in nghiêng")
                        
    # Kiểm tra toàn bộ 16 tài liệu xem có được in nghiêng vol và tạp chí không
    all_italic_terms_by_index = {
        9: ["Tạp chí Khoa học Trường Đại học Cần Thơ", "vol. 55"],
        10: ["Dong Thap University Journal of Science", "vol. 11"],
        11: ["Tạp chí Y Dược học Cần Thơ"],
        12: ["Tạp chí Y Dược học Cần Thơ"],
        13: ["Tạp chí Y Dược học Cần Thơ"],
        14: ["Tạp chí Y Dược học Cần Thơ"],
        15: ["Tạp chí Y Dược học Cần Thơ"],
        16: ["Tạp chí Khoa học Đại học Thủ Dầu Một"],
        17: ["Tạp chí Khoa học Đại học Thủ Dầu Một", "vol. 82"],
        18: ["Proceedings of IEEE International Conference on Computing, Applications and Systems (COMPAS)"],
        19: ["JOIV: International Journal on Informatics Visualization", "vol. 9"],
        20: ["International Journal of Informatics and Computation", "vol. 5"],
        21: ["Master's thesis"],
        22: ["Computers and Electronics in Agriculture", "vol. 211"],
        23: ["Agronomy", "vol. 14"],
        24: ["Smart Agricultural Technology", "vol. 5"]
    }
    
    for p_idx, terms in all_italic_terms_by_index.items():
        p = cell.paragraphs[p_idx]
        for term in terms:
            res = kiem_tra_in_nghieng_tu_khoa(p, term)
            if not res:
                italic_errors_refs.append(f"Para {p_idx} (Tài liệu [{p_idx - 8}]): Không tìm thấy cụm từ in nghiêng '{term}'")
            else:
                for pos, is_italic in res:
                    if not is_italic:
                        italic_errors_refs.append(f"Para {p_idx} (Tài liệu [{p_idx - 8}]): Cụm từ '{term}' tại vị trí {pos} CHƯA được in nghiêng")
                        
    if citation_errors:
        output.append("  [THẤT BẠI] Phát hiện sai lệch thông tin trích dẫn tài liệu tham khảo:")
        for err in citation_errors:
            output.append(f"    - {err}")
    else:
        output.append("  [THÀNH CÔNG] Thông tin các tài liệu tham khảo khớp 100% với báo cáo của Challenger 1.")
        
    if italic_errors_refs:
        output.append("  [THẤT BẠI] Phát hiện lỗi định dạng in nghiêng tài liệu tham khảo IEEE:")
        for err in italic_errors_refs:
            output.append(f"    - {err}")
    else:
        output.append("  [THÀNH CÔNG] Tất cả tên tạp chí, số tập, luận văn thạc sĩ trong tài liệu tham khảo đều được in nghiêng chính xác.")
        
    # Ghi log kết quả
    log_content = "\n".join(output)
    print(log_content)
    
    with open("D:\\IOT_NDNAM\\verify_result_v2.txt", "w", encoding="utf-8-sig") as f:
        f.write(log_content)
        
    print("\nKết quả xác minh v2 đã được ghi lại tại D:\\IOT_NDNAM\\verify_result_v2.txt")

if __name__ == "__main__":
    thuc_thi_xac_minh()
