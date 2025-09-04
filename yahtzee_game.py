import random

class YahtzeeGame:
    def __init__(self):
        self.dice = [0] * 5
        self.rolls_left = 3
        self.score_sheet = {}
        # TODO: Implement full Yahtzee rules and scoring

    def roll_dice(self, keep=None):
        if keep is None:
            keep = [False] * 5
        for i in range(5):
            if not keep[i]:
                self.dice[i] = random.randint(1, 6)
        self.rolls_left -= 1
        return self.dice
