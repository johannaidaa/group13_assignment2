def calc(category, dice):  # noqa: C901
    # count the dice
    n = [0, 0, 0, 0, 0, 0, 0]

    upper_section = {
    "Ones": 1,
    "Twos": 2,
    "Threes": 3,
    "Fours": 4,
    "Fives": 5,
    "Sixes": 6
    }

    for die in dice:
        n[die] = n[die] + 1
    if category in upper_section:
        value = upper_section[category]
        return n[value] * value

    elif category == "One pair":
        for v in range(1, 7):
            if n[v] >= 2:
                return v * 2
        return 0
    elif category == "Two pairs":
        pairs = []
        for v in range(1, 7):
            if n[v] >= 2:
                pairs.append(v)
            if n[v] >= 4:
                pairs.append(v)
        if len(pairs) >= 2:
            return pairs[-1] * 2 + pairs[-2] * 2
        return 0
    elif category == "Three of a kind":
        for v in range(6, 0, -1):
            if n[v] >= 3:
                return v * 3
        return 0
    elif category == "Four of a kind":
        for v in range(6, 0, -1):
            if n[v] >= 4:
                return v * 4
        return 0
    elif category == "Small straight":
        if n[1] == 1 and n[2] == 1 and n[3] == 1 and n[4] == 1 and n[5] == 1:
            return 15
        return 0
    elif category == "Large straight":
        if n[2] == 1 and n[3] == 1 and n[4] == 1 and n[5] == 1 and n[6] == 1:
            return 20
        return 0
    elif category == "Full house":
        if 3 in n and 2 in n or 5 in n:
            return sum(dice)
        return 0
    elif category == "Chance":
        return sum(dice)
    elif category == "Yatzy":
        if 5 in n:
            return 50
        return 0