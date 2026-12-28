from yatzy.game import Game


def test_roll_uses_given_random_values(monkeypatch):
    values = iter([1, 2, 3, 4, 5])
    monkeypatch.setattr("random.randint", lambda low, high: next(values))
    game = Game()
    game.action_roll()
    assert game.d == [1, 2, 3, 4, 5]
