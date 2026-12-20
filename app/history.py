import json
from datetime import datetime
from pathlib import Path

# Store history in your user folder (C:\Users\<you>\.copypaste_hotkeys\history.json)
# so it doesn't get mixed up with the code
HISTORY_FILE = Path.home() / ".copypaste_hotkeys" / "history.json"
MAX_ITEMS = 50  # keep the list from growing forever


class History:
    def __init__(self):
        self.items = self._load()

    def add(self, kind, text):
        """
        Remember a piece of text.
        kind is "copied" or "typed", so we know what happened to it.
        """
        if not text.strip():
            return  # no point saving empty stuff

        # If the exact same text was the last thing saved, don't add a duplicate
        if self.items and self.items[0]["text"] == text and self.items[0]["kind"] == kind:
            return

        self.items.insert(0, {          # newest goes on top
            "kind": kind,
            "text": text,
            "time": datetime.now().strftime("%H:%M"),
        })
        self.items = self.items[:MAX_ITEMS]  # chop off the oldest ones
        self._save()

    def clear(self):
        self.items = []
        self._save()

    # ---------- reading/writing the file ----------

    def _load(self):
        try:
            return json.loads(HISTORY_FILE.read_text(encoding="utf-8"))
        except (FileNotFoundError, json.JSONDecodeError):
            # First launch, or the file got corrupted: just start fresh
            return []

    def _save(self):
        HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)  # create the folder if needed
        HISTORY_FILE.write_text(
            json.dumps(self.items, ensure_ascii=False, indent=2),  # ensure_ascii=False keeps ă, ș, ț readable
            encoding="utf-8",
        )