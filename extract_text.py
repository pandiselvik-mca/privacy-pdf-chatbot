from pypdf import PdfReader

def extract_text(pdf_path):
    reader = PdfReader(pdf_path)
    pages = []
    for page in reader.pages:
        pages.append(page.extract_text() or "")
    return "\n".join(pages)

if __name__ == "__main__":
    text = extract_text("samples/Pandiselvi_K_Resume.pdf")
    print(text)