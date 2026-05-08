import art
import random
cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

"""
Blackjack Game Rules:

- Both player and computer start with 2 random cards.
- Cards:
    Ace = 11 or 1
    Face cards (J, Q, K) = 10
- A starting hand totaling 21 counts as Blackjack.
- Player can choose:
    'y' -> draw another card
    'n' -> pass
- Every time the player draws a card, the computer also draws a card.
- If total goes above 21 and hand contains an Ace (11),
  the Ace converts to 1 automatically.
- If player score goes above 21, player loses.
- If computer score goes above 21, player wins.
- Higher score under 21 wins.
- Equal scores result in a draw.
- Player can restart the game after each round.
"""

def deal_card():
    card = random.choice(cards)
    return card

def calculate_score(hand):
    total = sum(hand)
    if total == 21 and len(hand) == 2:
        score = 0
        return score
    if total > 21 and 11 in hand:
        hand.remove(11)
        hand.append(1)
        total = sum(hand)
    return total

def play_game():
    print(art.logo)
    computer_hand = []
    user_hand = []
    game_loop = True
    for _ in range(2):
        computer_hand.append(deal_card())
        user_hand.append(deal_card())
    if calculate_score(user_hand) == 0:
        print("Your final hand:", user_hand, "final score:", calculate_score(user_hand))
        print("Computer's final hand:", computer_hand[0], "final score:", computer_hand[0])
        print("Win with a Blackjack 😎")
        game_loop = False
    print("Your cards:", user_hand, "Current Score :", calculate_score(user_hand))
    print("Computer's first card:", computer_hand[0])


    while game_loop:
        draw_card = input("Type 'y' to get another card, type 'n' to pass:")
        if draw_card == "y":
            user_hand.append(deal_card())
            computer_hand.append(deal_card())
            if calculate_score(user_hand) < 21:
                print("Your cards:", user_hand, "Current Score :", calculate_score(user_hand))
                print("Computer's first card:", computer_hand[0])
            elif calculate_score(user_hand) > 21:
                print("Your final hand:" , user_hand, "final score:", calculate_score(user_hand))
                print("Computer's final hand:", computer_hand[0], "final score:", computer_hand[0])
                print("You went over. You lose 😭")
                game_loop = False

        if draw_card == "n":
            if calculate_score(computer_hand) > 21:
                print("Your final hand:", user_hand, "final score:", calculate_score(user_hand))
                print("Computer's final hand:", computer_hand, "final score:", calculate_score(computer_hand))
                print("Opponent went over. You win 😁")
            elif calculate_score(user_hand) > calculate_score(computer_hand):
                print("Your final hand:", user_hand, "final score:", calculate_score(user_hand))
                print("Computer's final hand:", computer_hand, "final score:", calculate_score(computer_hand))
                print("You win 😃")
            elif calculate_score(user_hand) < calculate_score(computer_hand):
                print("Your final hand:", user_hand, "final score:", calculate_score(user_hand))
                print("Computer's final hand:", computer_hand, "final score:", calculate_score(computer_hand))
                print("You lose 😤")
            elif calculate_score(user_hand) == calculate_score(computer_hand):
                print("Your final hand:", user_hand, "final score:", calculate_score(user_hand))
                print("Computer's final hand:", computer_hand, "final score:", calculate_score(computer_hand))
                print("Draw 🙃")
            game_loop = False
    restart = input("Do you want to play a game of Blackjack? Type 'y' or 'n':")
    if restart == "y":
        print("\n" * 50)
        play_game()


start_game = input("Do you want to play a game of Blackjack? Type 'y' or 'n':")
if start_game == "y":
    play_game()