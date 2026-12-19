import ctypes
from app.gui import MainWindow

# Makes the screenshot line up with the box when Windows scaling is 125%/150%
ctypes.windll.shcore.SetProcessDpiAwareness(2)

if __name__ == "__main__":
    MainWindow().run()