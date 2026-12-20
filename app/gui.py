import threading
import tkinter as tk
from tkinter import ttk
from app.history import History

from app.selector import RegionSelector
from app.capture import grab_region
from app.ocr import image_to_text
from app import clipboard
from app.hotkeys import HotkeyManager

class MainWindow:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("CopyPaste Hotkeys")
        self.root.geometry("420x480")  # taller, to fit the history list
        self.root.attributes("-topmost", True)

        self.history = History()

        self._build_buttons()
        self._build_text_box()
        self._build_bottom_bar()
        self._build_history_panel()
        self.refresh_history()

        self.hotkeys = HotkeyManager(
            self.root,{
            "<ctrl>+<alt>+c": self.on_capture,   # screenshot + OCR + copy
            "<ctrl>+<alt>+v": self.on_type,      # type out the text box
        })
        self.hotkeys.start()

        # When the window's X is clicked, clean up first
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)


    # ---------- building the window ----------

    def _build_buttons(self):
        bar = ttk.Frame(self.root, padding=6)
        bar.pack(fill="x")
        ttk.Button(bar, text="📷 Capture", command=self.on_capture).pack(side="left", padx=3)
        ttk.Button(bar, text="📋 Copy", command=self.on_copy).pack(side="left", padx=3)
        ttk.Button(bar, text="⌨ Type it", command=self.on_type).pack(side="left", padx=3)

    def _build_text_box(self):
        # This box holds the captured text, and you can also type or paste your own here
        self.text_box = tk.Text(self.root, wrap="word", height=8, font=("Segoe UI", 10))
        self.text_box.pack(fill="both", expand=True, padx=6)

    def _build_bottom_bar(self):
        bar = ttk.Frame(self.root, padding=6)
        bar.pack(fill="x")

        # How many seconds you get to click into the target box before typing starts
        ttk.Label(bar, text="Countdown:").pack(side="left")
        self.countdown = tk.IntVar(value=3)
        ttk.Spinbox(bar, from_=1, to=10, width=3, textvariable=self.countdown).pack(side="left")
        ttk.Label(bar, text="s").pack(side="left")

        self.on_top = tk.BooleanVar(value=True)
        ttk.Checkbutton(bar, text="Always on top", variable=self.on_top,
                        command=lambda: self.root.attributes("-topmost", self.on_top.get())
                        ).pack(side="left", padx=10)

        # A little line at the bottom that tells the user what's going on
        self.status = ttk.Label(self.root, text="Ready. Ctrl+Alt+C capture, Ctrl+Alt+V type", padding=(6, 0, 6, 6))
        self.status.pack(fill="x")

    def _build_history_panel(self):
        frame = ttk.LabelFrame(self.root, text="History (double-click to reuse)", padding=4)
        frame.pack(fill="both", expand=True, padx=6, pady=(0, 6))

        # A Listbox is a simple scrollable list of text lines
        self.history_list = tk.Listbox(frame, height=8, font=("Segoe UI", 9))
        scroll = ttk.Scrollbar(frame, command=self.history_list.yview)
        self.history_list.config(yscrollcommand=scroll.set)

        self.history_list.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

        # Double-click an entry to load it back into the text box
        self.history_list.bind("<Double-Button-1>", self.on_history_pick)

        ttk.Button(self.root, text="🗑 Clear history", command=self.on_clear_history).pack(pady=(0, 6))


    # ---------- small helpers ----------

    def get_text(self):
        # "1.0" = line 1, char 0. "end-1c" = the end, minus the newline tkinter always adds
        return self.text_box.get("1.0", "end-1c")

    def set_text(self, text):
        self.text_box.delete("1.0", "end")
        self.text_box.insert("1.0", text)

    def set_status(self, msg):
        self.status.config(text=msg)

    # ---------- what the buttons do ----------

    def on_capture(self):
        # Hide our window, otherwise it would end up in the screenshot
        self.root.withdraw()
        # Give Windows a moment to actually hide it before the overlay appears
        self.root.after(200, self._do_capture)

    def _do_capture(self):
        region = RegionSelector(self.root).select()
        self.root.update()  # make sure the overlay is really gone from the screen

        if region:
            text = image_to_text(grab_region(region))
            if text:
                self.set_text(text)
                clipboard.copy(text)
                self.history.add("copied", text)
                self.refresh_history()
                self.set_status(f"Captured {len(text)} characters and copied them.")
            else:
                self.set_status("Couldn't find any text there. Try a bigger area?")
        else:
            self.set_status("Capture cancelled.")

        self.root.deiconify()  # bring our window back

    def on_copy(self):
        clipboard.copy(self.get_text())
        self.history.add("copied", self.get_text())
        self.refresh_history()
        self.set_status("Copied to clipboard.")

    def on_type(self):
        text = self.get_text()
        if not text:
            self.set_status("Nothing to type. Capture something or write in the box.")
            return
        # Clicking our button put the focus on OUR window, so we count down
        # to give you time to click into the place you want to type
        self._countdown(self.countdown.get(), text)

    def _countdown(self, seconds, text):
        if seconds > 0:
            self.set_status(f"Click where you want to type... {seconds}")
            # Call ourselves again in 1 second, without freezing the window
            self.root.after(1000, self._countdown, seconds - 1, text)
        else:
            self.set_status("Typing...")
            # Typing takes a while. Running it in a separate thread keeps the window responsive.
            self.history.add("typed", text)
            self.refresh_history()
            threading.Thread(target=clipboard.type_text, args=(text,), daemon=True).start()
            self.set_status("Done!")

    def refresh_history(self):
        """Redraw the list so it matches what's saved."""
        self.history_list.delete(0, "end")
        for item in self.history.items:
            icon = "📋" if item["kind"] == "copied" else "⌨"
            # Show just the first line, cut short, so the list stays tidy
            preview = item["text"].splitlines()[0][:45]
            self.history_list.insert("end", f'{item["time"]}  {icon}  {preview}')

    def on_history_pick(self, event):
        selection = self.history_list.curselection()  # which row was clicked
        if not selection:
            return
        item = self.history.items[selection[0]]
        self.set_text(item["text"])
        self.set_status("Loaded from history. Copy it or type it again.")

    def on_clear_history(self):
        self.history.clear()
        self.refresh_history()
        self.set_status("History cleared.")

    def on_close(self):
        self.hotkeys.stop()  # stop listening for keys
        self.root.destroy()   # then actually close the window



    def run(self):
        self.root.mainloop()