from pynput import keyboard

class HotkeyManager:
    """
       Listens for shortcuts anywhere in Windows, even when our window isn't focused.
       It doesn't do any work itself, it just tells the GUI "hey, this key was pressed".
    """

    def __init__(self,root,actions):
        # root: the tkinter window, so we can hand work back to the GUI thread
        # actions: a dict like {"<ctrl>+<alt>+c": some_function}
        self.root = root
        self.listener = None

        # Wrap every function so it runs on the GUI thread, not the listener thread.
        # root.after(0, func) means "run func as soon as tkinter is free".
        self.bindings = {
            combo: (lambda f=func: self.root.after(0, f))
            for combo, func in actions.items()
        }

    def start(self):
        # GlobalHotKeys runs in the background, so this returns straight away
        self.listener = keyboard.GlobalHotKeys(self.bindings)
        self.listener.start()

    def stop(self):
        # Always stop it on exit, otherwise the app can hang when you close it
        if self.listener:
            self.listener.stop()
