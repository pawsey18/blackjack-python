from card import Card


class Player:
    def __init__(self, name: str = "Player"):
        self.name = name
        self.hand: list[Card] = []

    def add_card(self, card: Card) -> None:
        self.hand.append(card)

    def clear_hand(self) -> None:
        self.hand.clear()

    @property
    def score(self) -> int:
        total = sum(card.value for card in self.hand)
        aces = sum(1 for card in self.hand if card.rank == "Ace")

        while total > 21 and aces > 0:
            total -= 10
            aces -= 1

        return total

    def is_bust(self) -> bool:
        return self.score > 21

    def __str__(self) -> str:
        cards_str = ", ".join(str(card) for card in self.hand)
        return f"{self.name}: [{cards_str}] (Score: {self.score})"