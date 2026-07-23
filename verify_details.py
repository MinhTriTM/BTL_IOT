# -*- coding: utf-8-sig -*-
import os
import fitz

pdf_dir = r"D:\IOT_NDNAM\Schoolar\Trần Đức Tường"
files = {
    "[1]": "3421-Bài báo-398-1-10-20210422.pdf",
    "[2]": "DTHUJS.85.pdf",
    "[3]": "CTUMP.1342.pdf",
    "[4]": "CTUMP.1783.pdf", # or CTUMP.1783 (1).pdf
    "[5]": "CTUMP.2941.pdf",
    "[6]": "CTUMP.3144.pdf",
    "[7]": "CTUMP.3905.pdf"
}

with open("detailed_pdf_verification.txt", "w", encoding="utf-8-sig") as out:
    for key, filename in files.items():
        filepath = os.path.join(pdf_dir, filename)
        out.write(f"=== TÀI LIỆU {key}: {filename} ===\n")
        if not os.path.exists(filepath):
            out.write("File không tồn tại!\n\n")
            continue
            
        try:
            doc = fitz.open(filepath)
            out.write(f"Tổng số trang: {len(doc)}\n")
            
            # Trích xuất 1 dòng đầu/cuối của từng trang để kiểm tra số trang in trên giấy
            page_numbers_printed = []
            for i in range(len(doc)):
                page = doc[i]
                text = page.get_text().strip()
                lines = [l.strip() for l in text.split('\n') if l.strip()]
                # Tìm các chuỗi số trang
                # Thông thường số trang nằm ở đầu hoặc cuối trang
                first_few = lines[:3] if len(lines) >= 3 else lines
                last_few = lines[-3:] if len(lines) >= 3 else lines
                page_numbers_printed.append(f"Trang {i+1} (file PDF): đầu={first_few}, cuối={last_few}")
                
            out.write("Dữ liệu trang:\n")
            for item in page_numbers_printed:
                out.write(f"  {item}\n")
            
            # Thử tìm các thông tin về Vol, No, Year
            full_text = ""
            for page in doc:
                full_text += page.get_text()
            
            out.write("\nTìm kiếm từ khóa trong text:\n")
            import re
            keywords = ["vol", "no.", "tập", "số", "2019", "2021", "2022", "2023", "2024", "2025"]
            found_keywords = []
            for kw in keywords:
                matches = re.findall(rf".{{0,30}}{kw}.{{0,30}}", full_text, re.IGNORECASE)
                if matches:
                    found_keywords.append(f"'{kw}': {len(matches)} matches, ví dụ: {[m.strip().replace('\n', ' ') for m in matches[:3]]}")
            for fk in found_keywords:
                out.write(f"  {fk}\n")
                
            doc.close()
        except Exception as e:
            out.write(f"Lỗi: {str(e)}\n")
        out.write("\n")

print("Hoàn tất xác minh chi tiết PDF!")
