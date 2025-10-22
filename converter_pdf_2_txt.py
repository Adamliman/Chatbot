from pdfminer.high_level import extract_text

def pdf_to_txt(pdf_path, txt_path):
    text = extract_text(pdf_path)
    with open(txt_path, 'w', encoding='utf-8') as f:
        f.write(text)

# Example usage
pdf_file = "C:\\Users\\Liman\Documents\\Codes\\chatbot\\the-psychology-of-money-by-morgan-housel.pdf"
txt_file = "psychology_of_money.txt"
pdf_to_txt(pdf_file, txt_file)
print(f"Extracted text from '{pdf_file}' to '{txt_file}' using pdfminer")