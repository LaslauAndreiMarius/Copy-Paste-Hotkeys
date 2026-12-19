import time
import pyperclip
from pynput.keyboard import Controller

# One keyboard "robot" we reuse for all typing
keyboard = Controller()


def copy(text):
    """Put text on the normal Windows clipboard."""
    pyperclip.copy(text)


def type_text(text, delay=0.01):
    """
    Pretend to be a human typing the text, one key at a time.
    Sites can block Ctrl+V, but they can't tell this apart from real typing.
    """
    # The user is probably still holding Ctrl+Alt from the hotkey.
    # If we start typing right away, "a" becomes "Ctrl+Alt+a" and weird stuff happens,
    # so give them a moment to let go of the keys.
    time.sleep(0.4)

    for char in text:
        keyboard.type(char)
        # A tiny pause between letters: some sites drop keys if we're too fast
        time.sleep(delay)


def type_clipboard(delay=0.01):
    """Grab whatever is on the clipboard and type it out."""
    text = pyperclip.paste()
    if not text:
        print("Clipboard is empty, nothing to type.")
        return
    type_text(text, delay)