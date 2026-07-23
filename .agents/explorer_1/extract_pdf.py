# -*- coding: utf-8-sig -*-
import fitz  # PyMuPDF
import os

folders = [
    r"D:\IOT_NDNAM\Schoolar",
    r"D:\IOT_NDNAM\Schoolar\Trần Đức Tường"
]
output_txt = r"D:\IOT_NDNAM\.agents\explorer_1\pdf_extracted_text.txt"

with open(output_txt, "w", encoding="utf-8-sig") as f_out:
    for folder in folders:
        f_out.write(f"\n=========================================\n")
        f_out.write(f"THƯ MỤC: {folder}\n")
        f_out.write(f"=========================================\n")
        
        # Chỉ lấy các file PDF trực tiếp trong thư mục đó (không đệ quy để tránh lặp)
        files = [f for f in os.listdir(folder) if f.lower().endswith('.pdf') and os.path.isfile(os.path.join(folder, f))]
        
        for file in files:
            file_path = os.path.join(folder, file)
            f_out.write(f"\n--- FILE: {file} ---\n")
            try:
                doc = fitz.open(file_path)
                num_pages = len(doc)
                f_out.write(f"Số trang: {num_pages}\n")
                
                # Trích xuất văn bản từ trang 1
                if num_pages > 0:
                    text_p1 = doc[0].get_text()
                    # Trích xuất thêm trang 2 nếu trang 1 quá ngắn (ví dụ chỉ có bìa)
                    if len(text_p1.strip()) < 300 and num_pages > 1:
                        text_p1 += "\n--- TRANG 2 ---\n" + doc[1].get_text()
                    
                    # Chỉ lấy tối đa 2500 ký tự đầu tiên để phân tích
                    snippet = text_p1[:2500]
                    f_out.write(f"Nội dung trích xuất:\n{snippet}\n")
                else:
                    f_out.write("File PDF không có trang nào.\n")
                doc.close()
            except Exception as e:
                f_out.write(f"LỖI đọc file: {str(e)}\n")
            f_out.write("-" * 60 + "\n")

print(f"Đã trích xuất thông tin tất cả file PDF và lưu tại: {output_txt}")
