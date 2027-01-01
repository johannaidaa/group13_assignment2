import random

from yatzy.scoring import calc


class Game:
    def __init__(self, rng=random, scorecard=None):
        super().__init__()
        self.rng = rng
        self.d = [0, 0, 0, 0, 0]
        self.h = [False, False, False, False, False]
        self.r = 3
        self.sc = scorecard or {}
        self.turn = 1
        self.msg = ""

    def new_game(self):
        self.d = [0, 0, 0, 0, 0]
        self.h = [False, False, False, False, False]
        self.r = 3
        self.sc = {}
        self.turn = 1
        self.msg = "A new game. Press space to roll the dice."

    def action_roll(self):  # Rolling.
        if self.r == 0:
            self.msg = "No rolls left: choose a category and press enter."
            # show()
            return
        if self.turn > 15:
            return
        for die_index in range(5):
            if not self.h[die_index]:
                self.d[die_index] = self.rng.randint(1, 6)
        self.r = self.r - 1
        if self.r == 0:
            self.msg = "Choose a category and press enter."
        else:
            self.msg = "Hold dice with 1-5 and roll again, or score."
        # show()

    def action_hold(self, i):  # Holding
        # you can only hold after the first roll
        if self.r == 3:
            self.msg = "Roll the dice first."
        elif self.r == 0:
            self.msg = "No rolls left: choose a category."
        else:
            self.h[i] = not self.h[i]
            self.msg = ""

    def check_category(self, row, cats):
        if row < 6:
            category = cats[row]
        elif row == 6 or row == 7 or row == 17:
            self.msg = "Choose a category, not a sum."
            return
        else:
            category = cats[row - 2]
        if self.r == 3:
            self.msg = "Roll the dice first."
            return
        if category in self.sc and self.sc[category] is not None:
            self.msg = category + " is already used. Choose another category."
            return
        return category

    def calculate_category(self, c):
        points = calc(c, self.d)
        self.sc[c] = points
        if points == 0:
            self.msg = c + ": 0 points. A sacrifice."
        else:
            self.msg = c + ": " + str(points) + " points."

    def new_turn(self):
        self.turn = self.turn + 1
        self.r = 3
        self.h = [False, False, False, False, False]
        self.d = [0, 0, 0, 0, 0]

    def check_end(self):
        return self.turn > 15

    def calculate_uppersection(self, cats):
        upper_total = 0
        for category in cats[:6]:
            upper_total = upper_total + self.sc[category]
        return upper_total

    def calculate_total(self):
        total = 0
        for points in self.sc.values():
            if points is not None:
                total += points
        return total

    def check_bonus(self, u):
        return u >= 63

    def get_bonus(self, tot):
        return tot + 50

    def get_dice(self):
        return self.d

    def get_held_dice(self):
        return self.h

    def get_scorecard(self):
        return self.sc

    def get_rolls_left(self):
        return self.r

    def get_turn(self):
        return self.turn

    def get_message(self):
        return self.msg
