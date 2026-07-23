# -*- coding: utf-8-sig -*-
import docx
import os
import re

doc_path = r"D:\IOT_NDNAM\1. SPD2026.07.000 - ThuyetMinhNCKH_SANLUONGNAM_V1 - VanChiDo.docx"
output_report_path = r"D:\IOT_NDNAM\.agents\explorer_1\docx_analysis_result.txt"

def analyze_document(file_path):
    if not os.path.exists(file_path):
        print(f"File không tồn tại: {file_path}")
        return

    doc = docx.Document(file_path)
    
    keywords = ["cà chua", "sốt cà chua", "tomato"]
    
    # Kết quả rà soát từ khóa
    sensitive_findings = []
    
    # Cấu trúc tài liệu (chương mục)
    structure = []
    
    # Theo dõi tiêu đề hiện tại
    current_heading = "Không có tiêu đề (Phần mở đầu)"
    
    paragraph_index = 0
    # Duyệt qua các thành phần của tài liệu theo thứ tự xuất hiện
    # Trong python-docx, doc.paragraphs chứa các đoạn văn thường và tiêu đề
    # doc.tables chứa các bảng. Để duyệt theo đúng thứ tự xuất hiện thực tế (cả paragraph và table)
    # ta có thể duyệt qua body elements
    
    # Hàm kiểm tra từ khóa
    def check_text(text, location_desc):
        for kw in keywords:
            if re.search(r'\b' + re.escape(kw) + r'\b', text, re.IGNORECASE):
                sensitive_findings.append({
                    "keyword": kw,
                    "location": location_desc,
                    "heading": current_heading,
                    "text": text.strip()
                })
            elif kw in text.lower(): # Fallback cho cụm từ ghép không phân cách bởi r'\b'
                sensitive_findings.append({
                    "keyword": kw,
                    "location": location_desc,
                    "heading": current_heading,
                    "text": text.strip()
                })

    # Duyệt qua các đoạn văn
    for i, para in enumerate(doc.paragraphs):
        text = para.text.strip()
        style_name = para.style.name
        
        # Nhận diện tiêu đề dựa trên style hoặc định dạng
        is_heading = False
        if style_name.startswith("Heading") or style_name.startswith("Heading"):
            is_heading = True
        elif para.style.name == "Title":
            is_heading = True
        # Hoặc kiểm tra nếu đoạn văn in đậm và có số thứ tự ở đầu (như 1., I., A., 1.1)
        elif len(text) > 0 and para.runs and all(run.bold for run in para.runs if run.text.strip()) and re.match(r'^(\d+|[A-Z]|[IVXLCDM]+)(\.\d+)*\s+', text):
            is_heading = True
            
        if is_heading and text:
            current_heading = f"{style_name}: {text}"
            structure.append(current_heading)
            
        if text:
            check_text(text, f"Đoạn văn {i+1}")

    # Duyệt qua các bảng
    for table_idx, table in enumerate(doc.tables):
        for row_idx, row in enumerate(table.rows):
            for col_idx, cell in enumerate(row.cells):
                cell_text = cell.text.strip()
                if cell_text:
                    # Để tránh trùng lặp do cell merged
                    check_text(cell_text, f"Bảng {table_idx+1}, Hàng {row_idx+1}, Cột {col_idx+1}")

    # Ghi kết quả ra file báo cáo
    with open(output_report_path, "w", encoding="utf-8-sig") as f:
        f.write("=== CẤU TRÚC CHƯƠNG MỤC TÀI LIỆU ===\n")
        for item in structure:
            f.write(f"- {item}\n")
        f.write("\n")
        
        f.write("=== VỊ TRÍ CHỨA TỪ KHÓA NHẠY CẢM ===\n")
        if not sensitive_findings:
            f.write("Không tìm thấy từ khóa nhạy cảm nào.\n")
        else:
            f.write(f"Tìm thấy {len(sensitive_findings)} vị trí chứa từ khóa nhạy cảm:\n\n")
            for idx, finding in enumerate(sensitive_findings):
                f.write(f"{idx+1}. Từ khóa tìm thấy: \"{finding['keyword']}\"\n")
                f.write(f"   Vị trí: {finding['location']}\n")
                f.write(f"   Chương mục gần nhất: {finding['heading']}\n")
                f.write(f"   Nội dung: {finding['text']}\n")
                f.write("-" * 50 + "\n")
                
    print(f"Hoàn thành phân tích. Đã lưu kết quả tại: {output_report_path}")
    print(f"Tổng số từ khóa nhạy cảm phát hiện: {len(sensitive_findings)}")

if __name__ == "__main__":
    analyze_document(doc_path)
