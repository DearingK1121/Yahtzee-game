from yahtzee_game import YahtzeeGame
from high_scores import HighScores
from settings import Settings

class YahtzeeCLI:
    def __init__(self):
        self.game = YahtzeeGame()
        self.high_scores = HighScores()
        self.settings = Settings()

    def play(self):
        print("Welcome to Yahtzee!")
        while not self.is_game_over():
            self.show_status()
            self.roll_phase()
            self.choose_category()
        self.end_game()

    def is_game_over(self):
        return len(self.game.score_sheet) == 13  # 13 categories in Yahtzee

    def show_status(self):
        print(f"\nCurrent Dice: {self.game.dice}")
        print(f"Rolls left: {self.game.rolls_left}")
        print(f"Score Sheet: {self.game.score_sheet}")

    def roll_phase(self):
        self.game.rolls_left = 3
        keep = [False] * 5
        while self.game.rolls_left > 0:
            dice = self.game.roll_dice(keep)
            print(f"Rolled: {dice}")
            if self.game.rolls_left == 0:
                break
            keep_input = input("Enter dice to KEEP (e.g. 1 3 5 in CAPS), or press Enter to reroll all: ")
            if keep_input == "":
                keep = [False] * 5
            else:
                # Only keep dice if input is uppercase
                if keep_input == keep_input.upper():
                    keep = [str(i+1) in keep_input.split() for i in range(5)]
                else:
                    keep = [False] * 5

    def choose_category(self):
        available = [cat for cat in self.get_categories() if cat not in self.game.score_sheet]
        print(f"Available categories: {available}")
        category = input("Choose a category to score: ")
        while category not in available:
            category = input("Invalid. Choose a valid category: ")
        score = self.calculate_score(category)
        self.game.score_sheet[category] = score
        print(f"Scored {score} in {category}")

    def get_categories(self):
        return ["ones", "twos", "threes", "fours", "fives", "sixes", "three_of_a_kind", "four_of_a_kind", "full_house", "small_straight", "large_straight", "yahtzee", "chance"]

    def calculate_score(self, category):
        dice = self.game.dice
        counts = [dice.count(i) for i in range(1, 7)]
        if category == "ones":
            return counts[0] * 1
        elif category == "twos":
            return counts[1] * 2
        elif category == "threes":
            return counts[2] * 3
        elif category == "fours":
            return counts[3] * 4
        elif category == "fives":
            return counts[4] * 5
        elif category == "sixes":
            return counts[5] * 6
        elif category == "three_of_a_kind":
            if max(counts) >= 3:
                return sum(dice)
            return 0
        elif category == "four_of_a_kind":
            if max(counts) >= 4:
                return sum(dice)
            return 0
        elif category == "full_house":
            if 3 in counts and 2 in counts:
                return 25
            return 0
        elif category == "small_straight":
            straights = [set([1,2,3,4]), set([2,3,4,5]), set([3,4,5,6])]
            dice_set = set(dice)
            for straight in straights:
                if straight.issubset(dice_set):
                    return 30
            return 0
        elif category == "large_straight":
            if set([1,2,3,4,5]).issubset(dice) or set([2,3,4,5,6]).issubset(dice):
                return 40
            return 0
        elif category == "yahtzee":
            if max(counts) == 5:
                return 50
            return 0
        elif category == "chance":
            return sum(dice)
        return 0

    def end_game(self):
        total_score = sum(self.game.score_sheet.values())
        print(f"Game over! Your total score: {total_score}")
        name = input("Enter your name for high scores: ")
        self.high_scores.add_score(name, total_score)
        print("High Scores:")
        for entry in self.high_scores.scores[:5]:
            print(f"{entry['name']}: {entry['score']}")

if __name__ == "__main__":
    cli = YahtzeeCLI()
    cli.play()
