import json
import os

class HighScores:
    def __init__(self, filename="high_scores.json"):
        self.filename = filename
        self.scores = self.load_scores()

    def load_scores(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as f:
                return json.load(f)
        return []

    def add_score(self, name, score):
        self.scores.append({"name": name, "score": score})
        self.scores.sort(key=lambda x: x["score"], reverse=True)
        self.save_scores()

    def save_scores(self):
        with open(self.filename, "w") as f:
            json.dump(self.scores, f, indent=2)
