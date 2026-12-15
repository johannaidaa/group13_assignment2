from helper import roll, hold

def check_dice_values_after_rolling_dice(play):
   dice_values = [1, 2, 3, 4, 5]
   screen = play(dice_values, roll())
   assert screen.dice == dice_values