import mss
from PIL import Image
import pytesseract
import pyperclip

# Point to Tesseract if it's not on your PATH
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Region to capture (pixels): change these to where some text is on your screen
region = {"left": 100, "top": 100, "width": 600, "height": 200}

with mss.mss() as sct:
    shot = sct.grab(region)
    img = Image.frombytes("RGB", shot.size, shot.rgb)

text = pytesseract.image_to_string(img)
print("Found text:\n", text)
pyperclip.copy(text)
print("Copied to clipboard!")

