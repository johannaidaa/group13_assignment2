from helper import roll, hold


def test_check_dice_values_after_rolling_dice(play):
   dice_values = [1, 2, 3, 4, 5]
   screen = play(dice_values, roll())
   assert screen.dice == dice_values

def test_check_held_dice(play):
   dice_values = [2, 2, 4, 4, 5]
   first_die = 1
   second_die = 2
   screen = play(dice_values, roll() + hold(first_die, second_die))
   assert screen.held == [True, True, False, False, False]