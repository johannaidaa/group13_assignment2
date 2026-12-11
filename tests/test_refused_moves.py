"""Tests for moves that the game refuses."""

from helper import choose


def test_choosing_a_category_before_rolling(play):
    screen = play([], choose("Ones"))

    assert screen.status == "Roll the dice first."
