import random
import os
from shutil import chown

import hangman_words
import hangman_art

def hangman_game():
    # TODO-1: - Update the word list to use the 'word_list' from hangman_words.py

    lives = 6
    hint_used = False

    # TODO-3: - Import the logo from hangman_art.py and print it at the start of the game.
    print(hangman_art.logo)

    chosen_word = random.choice(hangman_words.word_list)


    placeholder = ""
    word_length = len(chosen_word)
    for position in range(word_length):
        placeholder += "_"
    print("Word to guess: " + placeholder)

    game_over = False
    correct_letters = []
    wrong_letters = []

    while not game_over:

        # TODO-6: - Update the code below to tell the user how many lives they have left.
        print(f"****************************{lives}/6 LIVES LEFT****************************")
        guess = input("Guess a letter: ").lower()

        # TODO-4: - If the user has entered a letter they've already guessed, print the letter and let them know.

        display = ""

        if guess == "i_am_the_developer":
            print(f"OH! Sorry master! The word is \"{chosen_word}\". Forgive me please.")
        elif guess == "hint":
            if not hint_used:
                len_chosen_word = len(chosen_word)
                random_letter_chosen_word = random.randrange(0, len_chosen_word)
                while chosen_word[random_letter_chosen_word] in correct_letters:
                    random_letter_chosen_word = random.randrange(0, len_chosen_word)
                print(f"Letter \"{chosen_word[random_letter_chosen_word]}\" is in the word.")
                hint_used = True
            else:
                print(f"Sorry you have used your hint. The letter was \"{chosen_word[random_letter_chosen_word]}\".")

        else:
            if guess in correct_letters:
                print(f"You have already guessed the letter: \"{guess}\"")
            for letter in chosen_word:
                if letter == guess:
                    display += letter
                    correct_letters.append(guess)
                elif letter in correct_letters:
                    display += letter
                else:
                    display += "_"

            print("Word to guess: " + display)

            # TODO-5: - If the letter is not in the chosen_word, print out the letter and let them know it's not in the word.
            #  e.g. You guessed d, that's not in the word. You lose a life.

            if guess not in chosen_word:
                if guess not in wrong_letters:
                    wrong_letters.append(guess)
                    print(f"You guessed \"{guess}\", that's not in the word. You lose a life.")
                    lives -= 1
                else:
                    print(f"You already guessed the letter: \"{guess}\" and it is not in the word.")

                if lives == 0:
                    game_over = True

                    # TODO 7: - Update the print statement below to give the user the correct word they were trying to guess.
                    print(f"***********************THE WORD WAS \"{chosen_word}\" YOU LOSE**********************")

            if "_" not in display:
                game_over = True
                print("****************************YOU WIN****************************")

            # TODO-2: - Update the code below to use the stages List from the file hangman_art.py
            print(hangman_art.stages[lives])

    exit_or_rerun = input("Type \"exit\" to exit the program or type \"rerun\" to rerun the program.\n")
    os.system('cls')
    if exit_or_rerun == "exit":
        print("Bye")
    elif exit_or_rerun == "rerun":
        hangman_game()

hangman_game()