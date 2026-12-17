from textual.widgets import DataTable, Footer, Header, Static
import random

class Game:
    def __init__(self):
        super().__init__()
        self.d = [0, 0, 0, 0, 0]
        self.h = [False, False, False, False, False]
        self.r = 3
        self.sc = {}
        self.turn = 1
        self.msg = ""

    def new_game(self):
        self.d = [0, 0, 0, 0, 0]
        self.h = [False, False, False, False, False]
        self.r = 3
        self.sc = {}
        self.turn = 1
        self.msg = "A new game. Press space to roll the dice."

    def action_roll(self): # Rolling.
        if self.r == 0:
            self.msg = "No rolls left: choose a category and press enter."
            # show()
            return
        if self.turn > 15:
            return
        for i in range(5):
            if not self.h[i]:
                self.d[i] = random.randint(1, 6)
        self.r = self.r - 1
        if self.r == 0:
            self.msg = "Choose a category and press enter."
        else:
            self.msg = "Hold dice with 1-5 and roll again, or score."
        # show()

    def action_hold(self, i): # Holding
        # you can only hold after the first roll
        if self.r == 3:
            self.msg = "Roll the dice first."
        elif self.r == 0:
            self.msg = "No rolls left: choose a category."
        else:
            self.h[i] = not self.h[i]
            self.msg = ""
