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


def test_held_die_keeps_its_value_when_rerolling(monkeypatch):
    values = iter([1, 2, 3, 4, 5, 6, 5, 4, 3])
    rng = random.Random()
    monkeypatch.setattr(rng, "randint", lambda low, high: next(values))
    game = Game(rng=rng)

    game.action_roll()
    game.action_hold(0)
    game.action_roll()

    assert game.d == [1, 6, 5, 4, 3]


def test_cannot_roll_more_than_three_times_in_a_turn(monkeypatch):
    values = iter(
        [
            1,
            1,
            1,
            1,
            1,
            2,
            2,
            2,
            2,
            2,
            3,
            3,
            3,
            3,
            3,
            4,
            4,
            4,
            4,
            4,
        ]
    )
    rng = random.Random()
    monkeypatch.setattr(rng, "randint", lambda low, high: next(values))
    game = Game(rng=rng)

    game.action_roll()
    game.action_roll()
    game.action_roll()

    assert game.r == 0
    dice_after_three_rolls = game.d.copy()

    game.action_roll()

    assert game.r == 0
    assert game.d == dice_after_three_rolls


def test_a_die_can_be_held_and_released():
    game = Game()
    game.action_roll()

    game.action_hold(0)
    assert game.h == [True, False, False, False, False]

    game.action_hold(0)
    assert game.h == [False, False, False, False, False]


def test_a_die_cannot_be_held_before_first_roll():
    game = Game()
    game.action_hold(0)
    assert game.h == [False, False, False, False, False]
    assert game.msg == "Roll the dice first."


def test_a_die_cannot_be_held_after_last_roll():
    game = Game()
    game.r = 0
    game.action_hold(0)
    assert game.h == [False, False, False, False, False]
    assert game.msg == "No rolls left: choose a category."


def test_new_turn_resets_round_state_and_keeps_scorecard():
    scorecard = {"Ones": 3}
    game = Game(scorecard=scorecard)
    game.d = [1, 2, 3, 4, 5]
    game.h = [True, False, False, False, False]
    game.r = 1
    game.turn = 4

    game.new_turn()

    assert game.d == [0, 0, 0, 0, 0]
    assert game.h == [False, False, False, False, False]
    assert game.r == 3
    assert game.turn == 5
    assert game.sc == scorecard


def test_new_game_resets_game_state():
    scorecard = {"Ones": 3}
    game = Game(scorecard=scorecard)
    game.d = [1, 2, 3, 4, 5]
    game.h = [True, False, False, False, False]
    game.r = 1
    game.turn = 4
    game.msg = "Old message"

    game.new_game()

    assert game.d == [0, 0, 0, 0, 0]
    assert game.h == [False, False, False, False, False]
    assert game.r == 3
    assert game.turn == 1
    assert game.sc == {}
    assert game.msg == "A new game. Press space to roll the dice."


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


def test_can_pick_category_from_empty_scorecard():
    game = Game()
    game.r = 2
    cats = ["Ones", "Twos", "Threes", "Fours", "Fives", "Sixes"]

    assert game.check_category(0, cats) == "Ones"


def test_cannot_pick_used_category():
    scorecard = {
        "Ones": 3,
        "Twos": 4,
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
    assert game.check_category(1, cats) is None


def test_cannot_pick_category_before_rolling():
    scorecard = {
        "Ones": 3,
        "Twos": 4,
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
    game.r = 3
    assert game.check_category(1, cats) is None


def test_calculate_category_records_score():
    game = Game()
    game.d = [1, 1, 4, 3, 5]
    game.calculate_category("Ones")
    assert game.sc["Ones"] == 2


def test_calculate_category_records_zero_points():
    game = Game()
    game.d = [3, 2, 4, 3, 5]
    game.calculate_category("Ones")
    assert game.sc["Ones"] == 0
    assert game.msg == "Ones: 0 points. A sacrifice."


def test_calculate_category_gives_correct_message():
    game = Game()
    game.d = [1, 1, 4, 3, 5]
    game.calculate_category("Ones")
    assert game.msg == "Ones: 2 points."


def test_if_game_has_not_ended():
    game = Game()
    game.turn = 15
    assert not game.check_end()


def test_if_game_has_ended():
    game = Game()
    game.turn = 16
    assert game.check_end()


def test_calculation_of_uppersection():
    scorecard = {
        "Ones": 2,
        "Twos": 4,
        "Threes": 6,
        "Fours": 8,
        "Fives": 10,
        "Sixes": 12,
    }

    cats = ["Ones", "Twos", "Threes", "Fours", "Fives", "Sixes"]
    game = Game(scorecard=scorecard)
    result = game.calculate_uppersection(cats)
    assert result == 42


def test_calculation_of_total_points():
    scorecard = {
        "Ones": 1,
        "Twos": 4,
        "Threes": None,
        "Fours": None,
        "Fives": None,
        "Sixes": None,
        "One pair": None,
        "Two pairs": None,
        "Three of a kind": 15,
        "Four of a kind": None,
        "Small straight": None,
        "Large straight": None,
        "Full house": None,
        "Chance": 20,
        "Yatzy": None,
    }

    game = Game(scorecard=scorecard)
    result = game.calculate_total()
    assert result == 40


def test_bonus_requires_63_points_or_more():
    game = Game()
    assert not game.check_bonus(62)
    assert game.check_bonus(63)
    assert game.check_bonus(64)


def test_get_bonus_adds_50_points():
    game = Game()
    result = game.get_bonus(150)
    assert result == 200


def test_get_dice_returns_the_game_dice():
    game = Game()

    assert game.get_dice() == [0, 0, 0, 0, 0]


def test_get_held_dice_returns_held_state():
    game = Game()

    assert game.get_held_dice() == [False, False, False, False, False]


def test_get_scorecard_returns_the_game_scorecard():
    scorecard = {"Ones": 3}
    game = Game(scorecard=scorecard)

    assert game.get_scorecard() == scorecard


def test_get_rolls_left_returns_number_of_rolls_remaining():
    game = Game()
    game.r = 2

    assert game.get_rolls_left() == 2


def test_get_turn_returns_current_turn():
    game = Game()
    game.turn = 4

    assert game.get_turn() == 4


def test_get_message_returns_current_message():
    game = Game()
    game.msg = "Roll the dice first."

    assert game.get_message() == "Roll the dice first."
