# -*- coding: utf-8-sig -*-
import docx
from docx.oxml.ns import qn

def lay_font_va_size(run):
    font_name = run.font.name
    if not font_name:
        rPr = run._element.rPr
        if rPr is not None:
            rFonts = rPr.rFonts
            if rFonts is not None:
                font_name = rFonts.get(qn('w:ascii'))
    
    size_pt = None
    if run.font.size:
        size_pt = run.font.size.pt
    
    return font_name, size_pt

def kiem_tra_toan_bo_tai_lieu():
    doc_path = r"D:\IOT_NDNAM\1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx"
    doc = docx.Document(doc_path)
    
    print("=== KIỂM TRA ĐỊNH DẠNG TÀI LIỆU TOÀN DIỆN ===")
    
    # 1. Kiểm tra cấu trúc bảng biểu
    print(f"Số lượng bảng biểu trong tài liệu: {len(doc.tables)}")
    for idx, table in enumerate(doc.tables):
        print(f"  Bảng {idx}: {len(table.rows)} hàng, {len(table.columns)} cột")
        # Kiểm tra xem số cột ở các hàng có đều nhau không
        for r_idx, row in enumerate(table.rows):
            if len(row.cells) != len(table.columns):
                print(f"    [CẢNH BÁO] Bảng {idx}, hàng {r_idx} có số cột không đều: {len(row.cells)}")
    
    # 2. Kiểm tra phông chữ và cỡ chữ của các đoạn văn ngoài bảng
    doc_para_font_issues = []
    for idx, p in enumerate(doc.paragraphs):
        if not p.text.strip():
            continue
        for r_idx, run in enumerate(p.runs):
            if not run.text.strip():
                continue
            font_name, size_pt = lay_font_va_size(run)
            # Nếu font_name hoặc size_pt không trùng khớp với chuẩn (Times New Roman, 13)
            # Lưu ý: Các tiêu đề lớn có thể có cỡ chữ khác hoặc in đậm, nhưng hãy thống kê để biết
            if font_name != "Times New Roman" or size_pt != 13.0:
                doc_para_font_issues.append((idx, r_idx, run.text[:20], font_name, size_pt))
                
    print(f"\nSố lượng run ngoài bảng có định dạng khác chuẩn (Times New Roman 13 Pt): {len(doc_para_font_issues)}")
    if len(doc_para_font_issues) > 0:
        print("Chi tiết các run ngoài bảng khác chuẩn (10 mẫu đầu tiên):")
        for issue in doc_para_font_issues[:10]:
            print(f"  Para {issue[0]}, Run {issue[1]} ('{issue[2]}'): font={issue[3]}, size={issue[4]}")
            
    # 3. Kiểm tra phông chữ và cỡ chữ trong các bảng
    table_font_issues = []
    for t_idx, table in enumerate(doc.tables):
        for r_idx, row in enumerate(table.rows):
            for c_idx, cell in enumerate(row.cells):
                for p_idx, p in enumerate(cell.paragraphs):
                    if not p.text.strip():
                        continue
                    for run_idx, run in enumerate(p.runs):
                        if not run.text.strip():
                            continue
                        font_name, size_pt = lay_font_va_size(run)
                        if font_name != "Times New Roman" or size_pt != 13.0:
                            table_font_issues.append((t_idx, r_idx, c_idx, p_idx, run_idx, run.text[:20], font_name, size_pt))
                            
    print(f"\nSố lượng run TRONG BẢNG có định dạng khác chuẩn (Times New Roman 13 Pt): {len(table_font_issues)}")
    if len(table_font_issues) > 0:
        print("Chi tiết các run trong bảng khác chuẩn (10 mẫu đầu tiên):")
        for issue in table_font_issues[:10]:
            print(f"  Bảng {issue[0]}, Hàng {issue[1]}, Cột {issue[2]}, Para {issue[3]}, Run {issue[4]} ('{issue[5]}'): font={issue[6]}, size={issue[7]}")
            
    # 4. Kiểm tra kỹ in nghiêng tên khoa học trong mục 10.1 (Bảng 0, Hàng 18, Cột 0, Para 2)
    # Hãy in văn bản mục 10.1 và định dạng in nghiêng của từng run
    print("\n=== CHI TIẾT MỤC 10.1 ===")
    cell_10 = doc.tables[0].rows[18].cells[0]
    p_10_1 = cell_10.paragraphs[2]
    print(f"Văn bản mục 10.1: {p_10_1.text[:200]}...")
    print("Các run trong mục 10.1:")
    for r_idx, run in enumerate(p_10_1.runs):
        font_name, size_pt = lay_font_va_size(run)
        print(f"  Run {r_idx} (italic={run.italic}, font={font_name}, size={size_pt}): '{run.text}'")

    # 5. Kiểm tra kỹ in nghiêng trong danh sách tài liệu tham khảo (Para 9 đến 24)
    print("\n=== CHI TIẾT DANH MỤC TÀI LIỆU THAM KHẢO ===")
    for p_idx in range(9, 25):
        p = cell_10.paragraphs[p_idx]
        print(f"\nTài liệu [{p_idx - 8}]: {p.text}")
        print("Các run in nghiêng:")
        for r_idx, run in enumerate(p.runs):
            if run.italic:
                font_name, size_pt = lay_font_va_size(run)
                print(f"  - Run {r_idx} (font={font_name}, size={size_pt}): '{run.text}'")

if __name__ == "__main__":
    kiem_tra_toan_bo_tai_lieu()
