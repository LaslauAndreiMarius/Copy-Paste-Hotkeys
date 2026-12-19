import tkinter as tk

class RegionSelector:
    """Darkened fullscreen overlay. Drag to select, Esc to cancel."""

    def __init__(self):
        self.region = None
        self.start_x = self.start_y = 0
        self.rect = None

        self.root = tk.Tk()
        self.root.attributes("-fullscreen", True)
        self.root.attributes("-alpha", 0.3)
        self.root.attributes("-topmost", True)
        self.root.configure(cursor="cross")

        self.canvas = tk.Canvas(self.root, bg="black", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        self.canvas.bind("<ButtonPress-1>", self.on_press)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)
        self.root.bind("<Escape>", lambda e: self.root.destroy())

    def on_press(self,event):
        self.start_x, self.start_y = event.x, event.y
        self.rect = self.canvas.create_rectangle(
            event.x, event.y, event.x, event.y, outline="red", width=2)

    def on_drag(self, event):
        self.canvas.coords(self.rect, self.start_x, self.start_y, event.x, event.y)

    def on_release(self, event):
        left, top = min(self.start_x, event.x), min(self.start_y, event.y)
        width, height = abs(event.x - self.start_x), abs(event.y - self.start_y)
        if width > 5 and height > 5:  # ignore accidental clicks
            self.region = {"left": left, "top": top, "width": width, "height": height}
        self.root.destroy()

    def select(self):
        """Show the overlay and return the region dict, or None if cancelled."""
        self.root.mainloop()
        return self.region

