import time
import pyperclip
from pynput.keyboard import Controller

def copy(text):
    pyperclip.copy(text)

def type_clipboard(delay_before=3):
    time.sleep(delay_before)
    Controller().type(pyperclip.paste())