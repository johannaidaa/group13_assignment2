def calc(category, dice):  # noqa: C901
    # Count the dice, starting from index 0 (unused).
    dice_counts = [0, 0, 0, 0, 0, 0, 0]
    for die in dice:
        dice_counts[die] = dice_counts[die] + 1
    
    upper_section = {
        "Ones": 1,
        "Twos": 2,
        "Threes": 3,
        "Fours": 4,
        "Fives": 5,
        "Sixes": 6
    }

    if category in upper_section:
        return upper_section_calc(category, dice_counts, upper_section)
    elif category == "One pair":
        return one_pair_calc(dice_counts)
    elif category == "Two pairs":
        return two_pairs_calc(dice_counts)
    elif category == "Three of a kind":
        return three_of_a_kind_calc(dice_counts)
    elif category == "Four of a kind":
        return four_of_a_kind_calc(dice_counts)
    elif category == "Small straight":
        return small_straight_calc(dice_counts)
    elif category == "Large straight":
        return large_straight_calc(dice_counts)
    elif category == "Full house":
        return full_house_calc(dice_counts, dice)
    elif category == "Chance":
        return chance_calc(dice)
    elif category == "Yatzy":
        return yatzy_calc(dice_counts)
    
def upper_section_calc(category, dice_counts, upper_section):
    value = upper_section[category]
    return dice_counts[value] * value

def one_pair_calc(dice_counts):
    for dice_value in range(6, 0, -1):
        if dice_counts[dice_value] >= 2:
            return dice_value * 2
    return 0

def two_pairs_calc(dice_counts):
    pairs = []
    for dice_value in range(1, 7):
        if dice_counts[dice_value] >= 2:
            pairs.append(dice_value)
        if dice_counts[dice_value] >= 4:
            pairs.append(dice_value)
    if len(pairs) >= 2:
        return pairs[-1] * 2 + pairs[-2] * 2
    return 0

def three_of_a_kind_calc(dice_counts):
    for dice_value in range(6, 0, -1):
        if dice_counts[dice_value] >= 3:
            return dice_value * 3
    return 0

def four_of_a_kind_calc(dice_counts):
    for dice_value in range(6, 0, -1):
        if dice_counts[dice_value] >= 4:
            return dice_value * 4
    return 0

def small_straight_calc(dice_counts):
    if all(dice_counts[dice_value] == 1 for dice_value in range(1, 6)):
        return 15
    return 0

def large_straight_calc(dice_counts):
    if all(dice_counts[dice_value] == 1 for dice_value in range(2, 7)):
        return 20
    return 0

def full_house_calc(dice_counts, dice):
    if 3 in dice_counts and 2 in dice_counts:
            return sum(dice)
    return 0

def chance_calc(dice):
    return sum(dice)

def yatzy_calc(dice_counts):
    if 5 in dice_counts:
        return 50
    return 0