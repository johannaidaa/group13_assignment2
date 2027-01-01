import pytest

from yatzy.scoring import calc

@pytest.mark.parametrize("category, dice, expected", [
    ("Ones", [1, 1, 2, 3, 4], 2),
    ("Ones", [2, 3, 4, 5, 6], 0),

    ("Twos", [2, 2, 3, 4, 5], 4),
    ("Twos", [1, 3, 4, 5, 6], 0),

    ("Threes", [3, 3, 4, 5, 6], 6),
    ("Threes", [1, 2, 4, 5, 6], 0),

    ("Fours", [4, 4, 5, 6, 1], 8),
    ("Fours", [1, 2, 3, 5, 6], 0),

    ("Fives", [5, 5, 6, 1, 2], 10),
    ("Fives", [1, 2, 3, 4, 6], 0),

    ("Sixes", [6, 6, 1, 2, 3], 12),
    ("Sixes", [1, 2, 3, 4, 5], 0),

    ("One pair", [1, 1, 3, 4, 5], 2),
    ("One pair", [1, 1, 1, 1, 1], 2),
    # ("One pair", [1, 1, 2, 2, 3], 4),

    ("Two pairs", [1, 1, 2, 2, 4], 6),
    ("Two pairs", [1, 2, 3, 4, 5], 0),

    ("Three of a kind", [1, 2, 6, 6, 6], 18),
    ("Three of a kind", [1, 2, 3, 4, 5], 0),

    ("Four of a kind", [1, 6, 6, 6, 6], 24),
    ("Four of a kind", [1, 2, 3, 4, 5], 0),

    ("Small straight", [1, 2, 3, 4, 5], 15),
    ("Small straight", [2, 3, 4, 5, 6], 0),

    ("Large straight", [2, 3, 4, 5, 6], 20),
    ("Large straight", [1, 2, 3, 4, 5], 0),

    ("Full house", [5, 5, 6, 6, 6], 28),
    ("Full house", [1, 2, 3, 4, 5], 0),
    # ("Full house", [1, 1, 1, 1, 1], 0),

    ("Chance", [1, 2, 3, 4, 5], 15),
    ("Chance", [6, 6, 6, 6, 6], 30),
    ("Chance", [1, 1, 1, 1, 1], 5),

    ("Yatzy", [1, 1, 1, 1, 1], 50),
    ("Yatzy", [1, 2, 3, 4, 5], 0),

])

def test_calc(category, dice, expected):
    assert calc(category, dice) == expected

@pytest.mark.xfail(strict=True, reason="Five of a kind is not a full house.")
def test_full_house_five_of_a_kind():
    assert calc("Full house", [1, 1, 1, 1, 1]) == 0

@pytest.mark.xfail(strict=True, reason="One pair shall sum the two dice of the highest pair.")
def test_one_pair_highest_pair():
    assert calc("One pair", [1, 1, 2, 2, 3]) == 4