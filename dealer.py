from deck import Deck
from player import Player


class Dealer(Player):
    def __init__(self, name: str = "Dealer"):
        super().__init__(name)

    def should_hit(self) -> bool:
        return self.score < 17

    def play_turn(self, deck: Deck) -> None:
        while self.should_hit():
            self.add_card(deck.deal())

    def display_hand(self, hide_hole_card: bool = False) -> str:
        if not self.hand:
            return f"{self.name}: [] (Score: 0)"

        if hide_hole_card:
            visible_card = self.hand[0]
            return f"{self.name}: [{visible_card}, [Hidden]] (Showing: {visible_card.value})"

        return str(self)