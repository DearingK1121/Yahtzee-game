import json
import os

class Settings:
    def __init__(self, filename="settings.json"):
        self.filename = filename
        self.settings = self.load_settings()

    def load_settings(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as f:
                return json.load(f)
        return {"sound": True, "theme": "default"}

    def save_settings(self):
        with open(self.filename, "w") as f:
            json.dump(self.settings, f, indent=2)
