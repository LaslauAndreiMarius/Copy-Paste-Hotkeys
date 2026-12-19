import queue
from pynput import keyboard

# pynput listens for keys on its own background thread.
# Tkinter (our selection overlay) gets cranky if it's opened from any
# thread other than the main one. So instead of doing the work right here,
# we just drop a small "job ticket" into a queue and let the main thread handle it.
jobs = queue.Queue()


def start_listening():
    """Start listening for our global shortcuts in the background."""
    listener = keyboard.GlobalHotKeys({
        "<ctrl>+<alt>+c": lambda: jobs.put("capture"),
        "<ctrl>+<alt>+v": lambda: jobs.put("paste"),
        "<ctrl>+<alt>+q": lambda: jobs.put("quit"),
    })
    listener.start()  # returns immediately, keeps running in the background
    return listener