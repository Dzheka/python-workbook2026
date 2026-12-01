def deal_hands(deck, num_players, cards_per_player):
    return [deck[i * cards_per_player:(i + 1) * cards_per_player]
            for i in range(num_players)]
