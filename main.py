import ctypes

#imports own files
from app.selector import RegionSelector
from app.capture import grab_region
from app.ocr import image_to_text
from app import clipboard

# Windows display scaling (125%, 150%...) would otherwise make
# the selected box and the screenshot not line up
ctypes.windll.shcore.SetProcessDpiAwareness(2)

def capture_text():
    region = RegionSelector().select()
    if region is None:
        print("Cancelled.")
        return
    text = image_to_text(grab_region(region))
    clipboard.copy(text)
    print(f"Copied:\n{text}")

if __name__ == "__main__": # starts only if you run it directly
    capture_text()