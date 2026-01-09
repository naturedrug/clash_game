import random
import json

class Player:
    def __init__(self, imposter : bool, card : str):
        self.imposter = imposter
        self.card = card

def choice(players_len : int):
    out_players = []

    imposter = random.randint(0, players_len - 1)

    for i in range(players_len):
        player = Player(imposter=False, card="")
        if (i == imposter):
            player.imposter = True

        player.card = get_random_card()

        out_players.append(player)

    return out_players


def get_random_card():
    clash_royale_cards = open("./clash_royale_cards.json", "r", encoding='utf-8')
    
    data = json.load(clash_royale_cards)

    card_index = random.randint(0, len(data) - 1)

    return data[card_index]