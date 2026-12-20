import sys
from pathlib import Path
import pytesseract


    #Tesseract isn't a Python library so it needs to be bundled separately

def _base_dir():
    # When running as an exe, PyInstaller unpacks files into a temp folder
    # and stores its path in sys._MEIPASS. Normally we just use the project folder.
    if getattr(sys, "frozen", False):
        return Path(sys._MEIPASS)
    return Path(__file__).resolve().parent.parent

pytesseract.pytesseract.tesseract_cmd = str(_base_dir() / "tesseract" / "tesseract.exe")


def image_to_text(img, lang="eng"):
    return pytesseract.image_to_string(img, lang=lang).strip()