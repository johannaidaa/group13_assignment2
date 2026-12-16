from textual.widgets import DataTable, Footer, Header, Static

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
        self.query_one(DataTable).move_cursor(row=0)
        self.show()