from dealer import Dealer
from deck import Deck
from player import Player


def play_round(player: Player, dealer: Dealer) -> None:
    deck = Deck()
    player.clear_hand()
    dealer.clear_hand()

    # Initial deal: 2 cards each
    for _ in range(2):
        player.add_card(deck.deal())
        dealer.add_card(deck.deal())

    print("\n--- New Round ---")
    print(dealer.display_hand(hide_hole_card=True))
    print(player)

    # Check for natural Blackjack on initial deal
    if player.score == 21 or dealer.score == 21:
        print("\n--- Final Hands ---")
        print(dealer.display_hand(hide_hole_card=False))
        print(player)

        if player.score == 21 and dealer.score == 21:
            print("Push! Both you and the dealer hit Blackjack.")
        elif player.score == 21:
            print(f"Blackjack! {player.name} wins!")
        else:
            print("Dealer has Blackjack! You lose.")
        return

    # Player turn
    while not player.is_bust():
        choice = input("\n[H]it or [S]tand? ").strip().lower()
        if choice == "h":
            card = deck.deal()
            player.add_card(card)
            print(f"You drew: {card}")
            print(player)
        elif choice == "s":
            break
        else:
            print("Invalid input. Enter 'h' to hit or 's' to stand.")

    if player.is_bust():
        print(f"\nBust! {player.name} went over 21. Dealer wins.")
        return

    # Dealer turn
    print("\n--- Dealer's Turn ---")
    print(dealer.display_hand(hide_hole_card=False))
    dealer.play_turn(deck)
    print(dealer.display_hand(hide_hole_card=False))

    # Determine winner
    print("\n--- Final Result ---")
    if dealer.is_bust():
        print(f"Dealer busts! {player.name} wins!")
    elif player.score > dealer.score:
        print(f"{player.name} wins ({player.score} vs {dealer.score})!")
    elif dealer.score > player.score:
        print(f"Dealer wins ({dealer.score} vs {player.score}).")
    else:
        print(f"Push! Tie at {player.score}.")


def main() -> None:
    print("=== Welcome to Console Blackjack ===")
    name = input("Enter your player name: ").strip() or "Player"
    player = Player(name)
    dealer = Dealer()

    while True:
        play_round(player, dealer)
        again = input("\nPress Enter to play again, or 'e' to exit: ").strip().lower()
        if again == "e":
            print(f"Thanks for playing, {player.name}!")
            break


if __name__ == "__main__":
    main()