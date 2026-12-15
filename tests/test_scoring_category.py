# Testing each scoring category

from helper import choose, roll


def test_ones_scores_only_ones(play):
    screen = play([1, 2, 1, 4, 5], roll() + choose("Ones"))

    assert screen.scores["Ones"] == "2"
    assert screen.scores["Total"] == "2"
    assert screen.status == "Ones: 2 points."

