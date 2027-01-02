# Testing each scoring category

from helper import choose, roll


def test_ones_scores_only_ones(play):
    screen = play([1, 2, 1, 4, 5], roll() + choose("Ones"))

    assert screen.scores["Ones"] == "2"
    assert screen.scores["Total"] == "2"
    assert screen.status == "Ones: 2 points."

def test_twos_scores_only_twos(play):
    screen = play([1, 2, 2, 4, 5], roll() + choose("Twos"))

    assert screen.scores["Twos"] == "4"
    assert screen.scores["Total"] == "4"
    assert screen.status == "Twos: 4 points."

def test_threes_scores_only_threes(play):
    screen = play([3, 2, 3, 4, 5], roll() + choose("Threes"))

    assert screen.scores["Threes"] == "6"
    assert screen.scores["Total"] == "6"
    assert screen.status == "Threes: 6 points."

def test_fours_scores_only_fours(play):
    screen = play([4, 4, 3, 4, 5], roll() + choose("Fours"))

    assert screen.scores["Fours"] == "12"
    assert screen.scores["Total"] == "12"
    assert screen.status == "Fours: 12 points."

def test_fives_scores_only_fives(play):
    screen = play([5, 2, 3, 4, 5], roll() + choose("Fives"))

    assert screen.scores["Fives"] == "10"
    assert screen.scores["Total"] == "10"
    assert screen.status == "Fives: 10 points."

def test_sixes_scores_only_sixes(play):
    screen = play([6, 2, 6, 4, 6], roll() + choose("Sixes"))

    assert screen.scores["Sixes"] == "18"
    assert screen.scores["Total"] == "18"
    assert screen.status == "Sixes: 18 points."

def test_one_pair_scores_only_one_pair(play):
    screen = play([1, 2, 3, 4, 4], roll() + choose("One pair"))

    assert screen.scores["One pair"] == "8"
    assert screen.scores["Total"] == "8"
    assert screen.status == "One pair: 8 points."

def test_one_pair_with_two_different_pairs(play):
    # SOLVED
    # Bug: The game should score the highest pair, but it scores the lowest pair instead.
    screen = play([1, 2, 2, 5, 5], roll() + choose("One pair"))

    assert screen.scores["One pair"] == "10"
    assert screen.scores["Total"] == "10"
    assert screen.status == "One pair: 10 points."

def test_two_pairs_scores_only_two_pairs(play):
    screen = play([1, 2, 2, 5, 5], roll() + choose("Two pairs"))

    assert screen.scores["Two pairs"] == "14"
    assert screen.scores["Total"] == "14"
    assert screen.status == "Two pairs: 14 points."

def test_three_of_a_kind_scores_only_three_of_a_kind(play):
    screen = play([1, 2, 2, 2, 5], roll() + choose("Three of a kind"))

    assert screen.scores["Three of a kind"] == "6"
    assert screen.scores["Total"] == "6"
    assert screen.status == "Three of a kind: 6 points."

def test_four_of_a_kind_scores_only_four_of_a_kind(play):
    screen = play([1, 2, 2, 2, 2], roll() + choose("Four of a kind"))

    assert screen.scores["Four of a kind"] == "8"
    assert screen.scores["Total"] == "8"
    assert screen.status == "Four of a kind: 8 points."

def test_small_straight_scores_only_small_straight(play):
    screen = play([1, 2, 3, 4, 5], roll() + choose("Small straight"))

    assert screen.scores["Small straight"] == "15"
    assert screen.scores["Total"] == "15"
    assert screen.status == "Small straight: 15 points."

def test_large_straight_scores_only_large_straight(play):
    screen = play([2, 3, 4, 5, 6], roll() + choose("Large straight"))

    assert screen.scores["Large straight"] == "20"
    assert screen.scores["Total"] == "20"
    assert screen.status == "Large straight: 20 points."

def test_full_house_scores_only_full_house(play):
    screen = play([2, 2, 3, 3, 3], roll() + choose("Full house"))

    assert screen.scores["Full house"] == "13"
    assert screen.scores["Total"] == "13"
    assert screen.status == "Full house: 13 points."

def test_full_house_scores_zero_when_five_of_a_kind(play):
    screen = play([1, 1, 1, 1, 1], roll() + choose("Full house"))

    assert screen.scores["Full house"] == "0"
    assert screen.scores["Total"] == "0"
    assert screen.status == "Full house: 0 points. A sacrifice."

# The Chance category test is in tests/test_characterisation.py

def test_yatzy_scores_only_yatzy(play):
    screen = play([6, 6, 6, 6, 6], roll() + choose("Yatzy"))

    assert screen.scores["Yatzy"] == "50"
    assert screen.scores["Total"] == "50"
    assert screen.status == "Yatzy: 50 points."


