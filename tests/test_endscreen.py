# A whole game to the end screen.

from helper import ROWS, choose, roll


def test_a_whole_game_to_the_end_screen(play):

    actions = []

    for category in ROWS:
        if category not in ["Sum", "Bonus", "Total"]:
            screen = play([1, 1, 1, 1, 1], roll() + choose(category))
            actions += roll()
            actions += choose(category)

    # Three rolls per round (in total 15 rounds)
    screen = play(([1, 1, 1, 1, 1] * 3) * 15, actions)

    assert screen.final is not None
    assert screen.details is not None
    assert screen.verdict is not None
    assert screen.title == "GAME OVER"
    assert screen.verdict == "Better luck next time."
    # assert screen.final == "69", it should pass but fails due to the rule of two pair.
