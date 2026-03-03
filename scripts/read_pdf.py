import pdfplumber
import argparse
import os

def read_pdf(file_path):
    # 檢查檔案是否存在
    if not os.path.exists(file_path):
        print(f"❌ 找不到檔案: {file_path}")
        return

    try:
        # 開啟 PDF 並提取文字
        with pdfplumber.open(file_path) as pdf:
            content = ""
            for i, page in enumerate(pdf.pages):
                text = page.extract_text()
                if text:
                    content += f"--- Page {i+1} ---\n{text}\n\n"
            
            if not content.strip():
                print("⚠️ 這份 PDF 似乎沒有可讀取的文字（可能是掃描圖檔）。")
                return

            # 1. 直接在 Terminal 印出結果
            print(content)
            
            # 2. 自動存一份純文字檔 (.txt) 方便之後餵給 AI
            output_name = os.path.splitext(file_path)[0] + "_content.txt"
            with open(output_name, "w", encoding="utf-8") as f:
                f.write(content)
            print(f"✅ 提取成功！文字檔已存至: {output_name}")

    except Exception as e:
        print(f"❌ 發生錯誤: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="PDF 文字提取工具")
    parser.add_argument("file", help="PDF 檔案路徑")
    args = parser.parse_args()
    read_pdf(args.file)