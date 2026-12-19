import tkinter as tk


class RegionSelector:
    """A dark see-through overlay over the whole screen. Drag a box, Esc to cancel."""

    def __init__(self, parent):
        self.region = None
        self.start_x = self.start_y = 0
        self.rect = None

        # Toplevel = an extra window that belongs to our main window
        self.top = tk.Toplevel(parent)
        self.top.attributes("-fullscreen", True)
        self.top.attributes("-alpha", 0.3)      # 30% visible, so you can see through it
        self.top.attributes("-topmost", True)
        self.top.configure(cursor="cross")

        self.canvas = tk.Canvas(self.top, bg="black", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        self.canvas.bind("<ButtonPress-1>", self.on_press)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)
        self.top.bind("<Escape>", lambda e: self.top.destroy())

    def on_press(self, event):
        # Remember where the drag started and draw a tiny red box there
        self.start_x, self.start_y = event.x, event.y
        self.rect = self.canvas.create_rectangle(
            event.x, event.y, event.x, event.y, outline="red", width=2)

    def on_drag(self, event):
        # Stretch the red box to follow the mouse
        self.canvas.coords(self.rect, self.start_x, self.start_y, event.x, event.y)

    def on_release(self, event):
        # Works no matter which direction you dragged in
        left, top = min(self.start_x, event.x), min(self.start_y, event.y)
        width, height = abs(event.x - self.start_x), abs(event.y - self.start_y)
        if width > 5 and height > 5:  # a tiny box is probably a misclick
            self.region = {"left": left, "top": top, "width": width, "height": height}
        self.top.destroy()

    def select(self):
        """Show the overlay, wait until it closes, and hand back the region (or None)."""
        self.top.focus_force()
        self.top.grab_set()     # all mouse clicks go to the overlay
        self.top.wait_window()  # pause here until the overlay is destroyed
        return self.region