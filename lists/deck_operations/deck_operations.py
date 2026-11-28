import random


def create_deck():
    ranks = [str(number) for number in range(2, 11)] + list("JQKA")
    return [rank + suit for suit in "HDCS" for rank in ranks]


def shuffle_deck(deck):
    result = deck.copy()
    random.shuffle(result)
    return result
