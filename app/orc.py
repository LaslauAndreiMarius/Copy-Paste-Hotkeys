import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def image_to_text(img, lang="eng"):
    return pytesseract.image_to_string(img, lang=lang).strip()