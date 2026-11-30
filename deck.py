import random
from card import Card, SUITS, RANKS


class Deck:
    def __init__(self):
        self.cards = [Card(rank, suit) for suit in SUITS for rank in RANKS]
        random.shuffle(self.cards)

    def deal(self) -> Card:
        if not self.cards:
            raise IndexError("Cannot deal from an empty deck.")
        return self.cards.pop()

    def __len__(self) -> int:
        return len(self.cards)