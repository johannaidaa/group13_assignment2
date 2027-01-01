"""Yatzy in the terminal."""

from rich.text import Text
from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Horizontal, Vertical
from textual.screen import ModalScreen
from textual.widgets import DataTable, Footer, Header, Static
from yatzy.scoring import calc
from yatzy.game import Game

# the categories
categories = [
    "Ones",
    "Twos",
    "Threes",
    "Fours",
    "Fives",
    "Sixes",
    "One pair",
    "Two pairs",
    "Three of a kind",
    "Four of a kind",
    "Small straight",
    "Large straight",
    "Full house",
    "Chance",
    "Yatzy",
]

# pips for each side of the die, row by row
faces = {
    0: ["         ", "    ?    ", "         "],
    1: ["         ", "    ●    ", "         "],
    2: [" ●       ", "         ", "       ● "],
    3: [" ●       ", "    ●    ", "       ● "],
    4: [" ●     ● ", "         ", " ●     ● "],
    5: [" ●     ● ", "    ●    ", " ●     ● "],
    6: [" ●     ● ", " ●     ● ", " ●     ● "],
}


class EndScreen(ModalScreen):
    """The screen at the end of the game."""

    BINDINGS = [
        Binding("n", "new", "New game"),
        Binding("q", "quit", "Quit"),
    ]

    def __init__(self, total, upper, bonus):
        super().__init__(id="end")
        self.total = total
        self.upper = upper
        self.bonus = bonus

    def compose(self) -> ComposeResult:
        if self.total >= 300:
            verdict = "Outstanding! A score for the wall."
        elif self.total >= 250:
            verdict = "Very good! The dice liked you."
        elif self.total >= 200:
            verdict = "Good game."
        elif self.total >= 150:
            verdict = "Not bad. The dice were against you."
        else:
            verdict = "Better luck next time."
        bonus = "Bonus: yes, 50 points" if self.bonus else "Bonus: no"
        with Vertical(id="dialog"):
            yield Static("GAME OVER", id="title")
            yield Static(str(self.total), id="final")
            yield Static("Upper section: " + str(self.upper) + "   " + bonus, id="details")
            yield Static(verdict, id="verdict")
            yield Static("[b]n[/b] new game    [b]q[/b] quit", id="keys")

    def action_new(self):
        self.app.pop_screen()
        self.app.new_game()


class YatzyApp(App):
    """The game."""

    TITLE = "Yatzy"
    CSS_PATH = "yatzy.tcss"
    BINDINGS = [
        Binding("space", "roll", "Roll"),
        Binding("1", "hold(0)", "Hold", key_display="1-5"),
        Binding("2", "hold(1)", "Hold 2", show=False),
        Binding("3", "hold(2)", "Hold 3", show=False),
        Binding("4", "hold(3)", "Hold 4", show=False),
        Binding("5", "hold(4)", "Hold 5", show=False),
        Binding("enter", "score", "Score"),
        Binding("n", "new_game", "New game"),
        Binding("q", "quit", "Quit"),
    ]

    def __init__(self):
        super().__init__()

        self.game = Game()

    def compose(self) -> ComposeResult:
        yield Header()
        with Horizontal(id="main"):
            with Vertical(id="left"):
                with Horizontal(id="dice"):
                    for i in range(5):
                        yield Static(id="die" + str(i), classes="die")
                yield Static(id="info")
                yield Static(id="status")
            yield DataTable(id="scorecard", cursor_type="row", zebra_stripes=True)
        yield Footer()

    def on_mount(self): # app.py
        tabular = self.query_one(DataTable)
        tabular.border_title = "Scorecard"
        tabular.add_column("Category", key="cat", width=15)
        tabular.add_column("Score", key="score", width=5)
        tabular.add_column("Possible", key="possible", width=8)
        for category in categories[:6]:
            tabular.add_row(category, "", "", key=category)
        tabular.add_row(Text("Sum", style="bold"), "", "", key="Sum")
        tabular.add_row(Text("Bonus", style="bold"), "", "", key="Bonus")
        for category in categories[6:]:
            tabular.add_row(category, "", "", key=category)
        tabular.add_row(Text("Total", style="bold"), "", "", key="Total")
        tabular.focus()
        self.game.msg = "Press space to roll the dice."
        self.show()

    def new_game(self): # point to game.py
        self.game.new_game()
        self.query_one(DataTable).move_cursor(row=0)
        self.show()

    def action_new_game(self): # app.py
        self.new_game()

    def action_roll(self):
        self.game.action_roll()
        self.show()

    def action_hold(self, number_key):
        # you can only hold after the first roll
        self.game.action_hold(number_key)
        self.show()

    def action_score(self):  # noqa: C901
        tabular = self.query_one(DataTable)
        row = tabular.cursor_row
        # the rows Sum and Bonus are between the sections
        category = ""
        if row < 6:
            category = categories[row]
        elif row == 6 or row == 7 or row == 17:
            self.game.msg = "Choose a category, not a sum."
            self.show()
            return
        else:
            category = categories[row - 2]
        result = self.game.check_category(category)
        self.show()

        if result is None:
            return

        # calc
        self.game.calculate_category(result)
        
        # new turn
        self.game.new_turn()
        self.show()

        # checking bonus if turn is over 15 and if it passes the bonus requirements.
        if self.game.check_end():
            uppersection = self.game.calculate_uppersection(categories)
            total = self.game.calculate_total()

            # bonus if 63 or more
            if self.game.check_bonus(uppersection):
                self.game.get_bonus(total)
            self.push_screen(EndScreen(total, uppersection, uppersection >= 63))

    def on_data_table_row_selected(self, event):
        self.action_score()

    def show(self):  # noqa: C901, belongs to app.py.
        for die_index in range(5):
            widget = self.query_one("#die" + str(die_index), Static)
            txt = Text()
            if self.game.h[die_index]:
                style = "bold yellow"
            elif self.game.d[die_index] == 0:
                style = "grey50"
            else:
                style = "bold white"
            txt.append("╭─────────╮\n", style=style)
            for line in faces[self.game.d[die_index]]:
                txt.append("│" + line + "│\n", style=style)
            txt.append("╰─────────╯\n", style=style)
            if self.game.h[die_index]:
                txt.append("   HELD    ", style="bold black on yellow")
            else:
                txt.append("     " + str(die_index + 1) + "     ", style="grey50")
            widget.update(txt)
            widget.set_class(self.game.h[die_index], "held")
        tabular = self.query_one(DataTable)
        uppersection = 0
        total = 0
        for category in categories:
            if category in self.game.sc:
                tabular.update_cell(category, "score", Text(str(self.game.sc[category]), style="bold"))
                tabular.update_cell(category, "possible", "")
                total = total + self.game.sc[category]
                if category in categories[:6]:
                    uppersection = uppersection + self.game.sc[category]
            else:
                tabular.update_cell(category, "score", "")
                if self.game.r < 3:
                    p = calc(category, self.game.d)
                    tabular.update_cell(category, "possible", Text(str(p), style="green" if p > 0 else "grey50"))
                else:
                    tabular.update_cell(category, "possible", "")
        tabular.update_cell("Sum", "score", Text(str(uppersection), style="bold"))
        tabular.update_cell("Sum", "possible", Text(str(uppersection) + "/63", style="grey50"))
        if uppersection > 63:
            tabular.update_cell("Bonus", "score", Text("50", style="bold green"))
            total = total + 50
        else:
            tabular.update_cell("Bonus", "score", "")
        tabular.update_cell("Total", "score", Text(str(total), style="bold yellow"))
        if self.game.turn > 15:
            info = "Game over"
        else:
            info = (
                "Round "
                + str(self.game.turn)
                + " of 15     Rolls "
                + "● " * self.game.r
                + "○ " * (3 - self.game.r)
            )
        self.query_one("#info", Static).update(info)
        self.query_one("#status", Static).update(self.game.msg)

    def old_bonus(self):
        uppersection = 0
        for category in categories[:6]:
            uppersection = uppersection + self.sc.get(category, 0)
        return uppersection >= 63 and 50 or 0
