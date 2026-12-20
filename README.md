# CopyPaste Hotkeys

I kept running into the same small annoyance: some websites won't let you copy their text, and others won't let you paste into their fields. So I built a small tool for myself to get around both, and used it as a chance to practice Python.

It takes a screenshot of whatever area you select, reads the text with OCR, and puts it on your clipboard. When pasting is blocked, it types the text out key by key, just like you would.

![demo](docs/demo.gif)

## Features

- Select any area of the screen and copy the text in it
- Paste by simulating keystrokes, for fields that block Ctrl+V
- Type your own text from the app's text box
- Global hotkeys that work while the app is in the background
- History of everything you copied and typed, saved between sessions

## Hotkeys

| Shortcut | Action |
|---|---|
| Ctrl+Alt+C | Select an area and copy its text |
| Ctrl+Alt+V | Type out the current text |

## Download

Grab `CopyPasteHotkeys.exe` from the [Releases](../../releases) page and run it. Nothing to install.

Windows Defender may warn about the file. This is a common false positive for apps packaged with PyInstaller.

## Run from source

You'll need Python 3 and [Tesseract OCR](https://github.com/UB-Mannheim/tesseract/wiki) installed.

```
git clone https://github.com/LaslauAndreiMarius/Copy-Paste-Hotkeys.git
cd Copy-Paste-Hotkeys
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

## Project structure

```
main.py            entry point
app/
├── gui.py         main window
├── selector.py    drag-to-select overlay
├── capture.py     screenshots
├── ocr.py         image to text
├── clipboard.py   copying and simulated typing
├── hotkeys.py     global shortcuts
└── history.py     saved history
```


## Third-party software

The `tesseract/` folder contains a bundled copy of [Tesseract OCR](https://github.com/tesseract-ocr/tesseract), licensed under the Apache License 2.0. Its license file is included in that folder.


## Built with

Python, tkinter, mss, Pillow, pytesseract, pyperclip, pynput, PyInstaller
