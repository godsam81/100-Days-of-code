from art import logo
from os import system
import random


def blackjack():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    player_cards = []
    computer_cards = []

    def pick_random_player_card(number_of_cards):
        for i in range(number_of_cards):
            player_cards.append(random.choice(cards))
            if total_card_count(player_cards) > 21 and 11 in player_cards:
                player_cards.remove(11)
                player_cards.append(1)
        return player_cards

    def pick_random_computer_card(number_of_cards):
        for i in range(number_of_cards):
            computer_cards.append(random.choice(cards))
            if total_card_count(computer_cards) > 21 and 11 in computer_cards:
                computer_cards.remove(11)
                computer_cards.append(1)
        return computer_cards

    def total_card_count(computer_or_player_cards):
        total_card_count = 0
        for i in computer_or_player_cards:
            total_card_count += i
        return total_card_count

    def end_game(print_score, calculate):
        if print_score:
            print(f"Your final hand: {player_cards}, final score: {total_card_count(player_cards)}")

            print(f"Computer's final hand: {computer_cards}, final score: {total_card_count(computer_cards)}")
        if calculate:
            if total_card_count(player_cards) == total_card_count(computer_cards):
                print("Its a draw 🙃")
                blackjack()
            elif total_card_count(player_cards) > total_card_count(computer_cards):
                print("You win 😃")
                blackjack()
            elif total_card_count(computer_cards) > total_card_count(player_cards):
                print("You lose 😤")
                blackjack()

    def generate_a_random_card():

        if len(player_cards) >= 2:
            amount_of_card = 1
        else:
            amount_of_card = 2

        pick_random_card_p = pick_random_player_card(amount_of_card)
        print(f"Your cards: {pick_random_card_p}, current score: {total_card_count(player_cards)} ")

        first_time = False

        if total_card_count(computer_cards) < 17:
            pick_random_card_c = pick_random_computer_card(amount_of_card)
            print(f"Computer's first card: {pick_random_card_c[0]}")
        if total_card_count(player_cards) == 21 and len(player_cards) == 2:
            print(f"Your final hand: {player_cards}, final score: {total_card_count(player_cards)}")
            print(f"Computer's final hand: {computer_cards}, final score: {total_card_count(computer_cards)}")
            print("Win with a Blackjack 😎")
            blackjack()
        if total_card_count(computer_cards) == 21 and len(computer_cards) == 2:
            print(f"Your final hand: {player_cards}, final score: {total_card_count(player_cards)}")
            print(f"Computer's final hand: {computer_cards}, final score: {total_card_count(computer_cards)}")
            print("Lose, opponent has Blackjack 😱")
            blackjack()
        if total_card_count(player_cards) > 21:
            print(f"Your final hand: {player_cards}, final score: {total_card_count(player_cards)}")
            print("You went over. You lose 😭")
            blackjack()
        else:
            another_card = input("Type 'y' to get another card, type 'n' to pass: ").lower()
            if another_card == "y":
                generate_a_random_card()
            elif another_card == "n":
                if total_card_count(computer_cards) < 17:
                    while total_card_count(computer_cards) < 17:
                        pick_random_computer_card(1)
                if total_card_count(computer_cards) > 21:
                    print(f"Your final hand: {player_cards}, final score: {total_card_count(player_cards)}")
                    print(f"Computer's final hand: {computer_cards}, final score: {total_card_count(computer_cards)}")
                    print("Computer went over. You win 😁")
                    blackjack()
                else:
                    end_game(True, True)

    def game_start():
        play_the_game = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ").lower()
        if play_the_game == "y":
            system('cls')
            print(logo)
            generate_a_random_card()
        else:
            print("Thank you for playing. Goodbye!")

    game_start()


blackjack()


