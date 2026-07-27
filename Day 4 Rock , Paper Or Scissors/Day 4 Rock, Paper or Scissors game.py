import random
import os

def rock_paper_or_scissors():
    rock = '''
        _______
    ---'   ____)
          (_____)
          (_____)
          (____)
    ---.__(___)
    '''

    paper = '''
        _______
    ---'   ____)____
              ______)
              _______)
             _______)
    ---.__________)
    '''

    scissors = '''
        _______
    ---'   ____)____
              ______)
           __________)
          (____)
    ---.__(___)
    '''

    game_images = [rock, paper, scissors]
    items_in_words = ["Rock", "Paper", "Scissors"]
    user_choice = int(input("What do you choose? Type 0 for Rock, 1 for Paper, or 2 for Scissors.\n"))
    computer_choice = random.randint(0,2)

    if user_choice == 0 or user_choice == 1 or user_choice == 2:
        print(f"You chose: {items_in_words[user_choice]} {game_images[user_choice]}")
        print(f"Computer chose: {items_in_words[computer_choice]} {game_images[computer_choice]}")

        if user_choice == computer_choice:
            print("It's a Draw!")
        elif ((user_choice == 0 and computer_choice == 1)
            or (user_choice == 1 and computer_choice == 2)
            or (user_choice == 2 and computer_choice == 0)):
            print("You Lose")
        elif ((user_choice == 1 and computer_choice == 0)
            or (user_choice == 2 and computer_choice == 1)
            or (user_choice == 0 and computer_choice == 2)):
            print("You Win!")

    else:
        print("You typed an invalid number, you lose!")

    exit_or_rerun = input("Type \"exit\" to exit the program or type \"rerun\" to rerun the program.\n")
    os.system('cls')
    if exit_or_rerun == "exit":
        print("Bye")
    elif exit_or_rerun == "rerun":
        rock_paper_or_scissors()

rock_paper_or_scissors()