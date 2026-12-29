import random

import pytest

from yatzy.game import Game


def test_roll_uses_given_random_values(monkeypatch):
    values = iter([1, 2, 3, 4, 5])
    monkeypatch.setattr("random.randint", lambda low, high: next(values))
    game = Game()
    game.action_roll()
    assert game.d == [1, 2, 3, 4, 5]


def test_roll_uses_injected_random_source(monkeypatch):
    values = iter([1, 2, 3, 4, 5])
    rng = random.Random()
    monkeypatch.setattr(rng, "randint", lambda low, high: next(values))
    game = Game(rng=rng)
    game.action_roll()
    assert game.d == [1, 2, 3, 4, 5]


def test_game_can_start_with_prepared_scorecard():
    scorecard = {
    "Ones": 3,
    "Twos": 8,
    "Threes": None,
    "Fours": None,
    "Fives": None,
    "Sixes": None,
    "One pair": None,
    "Two pairs": None,
    "Three of a kind": None,
    "Four of a kind": None,
    "Small straight": None,
    "Large straight": None,
    "Full house": None,
    "Chance": None,
    "Yatzy": None,
    }

    game = Game(scorecard=scorecard)
    assert game.sc == scorecard

@pytest.mark.xfail(strict=True, reason="Failing because of a bug in the game")
def test_can_pick_unused_category():
    scorecard = {
        "Ones": 3,
        "Twos": None,
        "Threes": None,
        "Fours": None,
        "Fives": None,
        "Sixes": None,
        "One pair": None,
        "Two pairs": None,
        "Three of a kind": None,
        "Four of a kind": None,
        "Small straight": None,
        "Large straight": None,
        "Full house": None,
        "Chance": None,
        "Yatzy": None,
        }

    cats = ["Ones", "Twos", "Threes", "Fours", "Fives", "Sixes"]
    game = Game(scorecard=scorecard)
    game.r = 2
    assert game.check_category(1, cats) == "Twos"
