import random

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
