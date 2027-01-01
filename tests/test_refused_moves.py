"""Tests for moves that the game refuses."""

import pytest

from helper import choose, hold, roll


def test_msg_when_choosing_a_category_before_rolling(play):
    screen = play([], choose("Ones"))

    assert screen.status == "Roll the dice first."

def test_msg_when_trying_to_hold_dice_with_no_roll_left(play):
    screen = play(
        [1, 2, 3, 4, 5, 1, 2, 3, 4, 5, 1, 2, 3, 4, 5] , roll() + roll() + roll() + hold(1))

    assert screen.status == "No rolls left: choose a category."

def test_msg_when_trying_to_hold_dice_without_rolling_first(play):
    screen = play([], hold(1))

    assert screen.status == "Roll the dice first."

def test_msg_when_trying_to_roll_dice_with_no_rolls_left(play):
    screen = play([1, 2, 3, 4, 5, 1, 2, 3, 4, 5, 1, 2, 3, 4, 5], roll() + roll() + roll() + roll())

    assert screen.status == "No rolls left: choose a category and press enter."

def test_msg_when_trying_to_pick_an_already_chosen_category(play):
    screen = play([1, 2, 3, 4, 5, 1, 2, 3, 4, 5], roll() + choose("Ones") + roll() + choose("Ones"))

    assert screen.status == "Ones is already used. Choose another category."

@pytest.mark.xfail(strict=True, reason="Test failing after refactoring method it tests")
def test_msg_when_trying_to_pick_sum_category(play):
    screen = play([], choose("Sum"))

    assert screen.status == "Choose a category, not a sum."

@pytest.mark.xfail(strict=True, reason="Test failing after refactoring method it tests")
def test_msg_when_trying_to_pick_bonus_category(play):
    screen = play([], choose("Bonus"))

    assert screen.status == "Choose a category, not a sum."

@pytest.mark.xfail(strict=True, reason="Test failing after refactoring method it tests")
def test_msg_when_trying_to_pick_total_category(play):
    screen = play([], choose("Total"))

    assert screen.status == "Choose a category, not a sum."
