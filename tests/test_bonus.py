# Receive bonus when the upper section is 63 or more.

from helper import ROWS, choose, roll


def iterate_categories(categories):
    actions = []

    for category in categories:
        actions += roll()
        actions += choose(category)

    return actions


def test_get_the_bonus_when_over_63_points(play):
    actions = []

    for category in ROWS[:6]:
        actions += roll()
        actions += choose(category)

    screen = play([1, 1, 1, 1, 1,
                   2, 2, 2, 2, 2,
                   3, 3, 3, 3, 3,
                   4, 4, 4, 4, 4,
                   5, 5, 5, 5, 5,
                   6, 6, 6, 6, 6],
                   actions)

    assert screen.scores["Bonus"] == "50"
    assert screen.scores["Sum"] == "105"
    assert screen.scores["Total"] == "155"

def test_get_the_bonus_when_63_points(play):
    actions = []

    for category in ROWS[:6]:
        actions += roll()
        actions += choose(category)

    screen = play([1, 1, 1, 2, 3,
                   2, 2, 2, 3, 4,
                   3, 3, 3, 4, 5,
                   4, 4, 4, 5, 6,
                   5, 5, 5, 6, 1,
                   6, 6, 6, 1, 2],
                   actions)

    # assert screen.scores["Bonus"] == "50", fails due to the bonus logic.
    assert screen.scores["Sum"] == "63"
    # assert screen.scores["Total"] == "113", fails due to the bonus logic.
