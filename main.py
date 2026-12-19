import ctypes

#imports own files
from app.selector import RegionSelector
from app.capture import grab_region
from app.ocr import image_to_text
from app import clipboard
from app import hotkeys

# Windows display scaling (125%, 150%...) otherwise makes the box
# you draw and the screenshot we take not line up
ctypes.windll.shcore.SetProcessDpiAwareness(2)


def capture_text():
    """Let the user draw a box, read the text inside it, copy it."""
    region = RegionSelector().select()
    if region is None:
        print("Selection cancelled.")
        return

    text = image_to_text(grab_region(region))
    if not text:
        print("Couldn't find any text there, try a bigger area?")
        return

    clipboard.copy(text)
    print(f"Copied:\n{text}\n")


def main():
    hotkeys.start_listening()
    print("Running in the background!")
    print("  Ctrl+Alt+C  ->  capture text")
    print("  Ctrl+Alt+V  ->  type the clipboard")
    print("  Ctrl+Alt+Q  ->  quit")

    # The main loop: wait for a job ticket, then do it.
    while True:
        job = hotkeys.jobs.get()  # waits here until a hotkey is pressed
        if job == "capture":
            capture_text()
        elif job == "paste":
            clipboard.type_clipboard()
        elif job == "quit":
            print("Bye!")
            break


if __name__ == "__main__": # starts only if you run it directly
    main()