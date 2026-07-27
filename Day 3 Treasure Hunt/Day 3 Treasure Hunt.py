import os

def treasure_hunt():
    print(r'''
    *******************************************************************************
            |                   |                  |                     |
    _________|________________.=""_;=.______________|_____________________|_______
    |                   |  ,-"_,=""     `"=.|                  |
    |___________________|__"=._o`"-._        `"=.______________|___________________
            |                `"=._o`"=._      _`"=._                     |
    _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
    |                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
    |___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
            |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
    _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
    |                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
    |___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
    ____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
    /______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
    ____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
    /______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
    ____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
    /______/______/______/______/______/______/______/______/______/______/_____ /
    *******************************************************************************
    ''')
    print("Welcome to Treasure Island.")
    print("Your mission is to find the treasure.")
    print("Ahead of you, the road splits into two mysterious paths. "
        "One may lead to the hidden treasure, while the other could lead to certain doom."
        " Which path will you choose: left or right?")
    left_right = input().lower().strip() # .lower function saves the input in lowercase instead of the wording used by the user.
    print(left_right)                    # .strip functions removes the spaces from the input.

    if left_right == "left":
        print('You chose the left path and safely make your way through the jungle. '
            'After a long walk, you arrive at the edge of a mysterious lake.'
            '\nThere is a small boat tied to the shore, but the water seems calm enough to swim across.'
            '\nWhat do you do? Type "swim" or "boat".''')
        swim_or_boat = input().lower().strip()
        if swim_or_boat == "swim":
            print("The lake was deeper and colder than expected. "
                "You never reach the shore. Game Over.")
        elif swim_or_boat == "boat":
            print("You climb into the boat and begin rowing across the lake."
                "\nAfter a peaceful journey, you reach an ancient temple. "
                "Three doors stand before you: one red, one blue, and one yellow."
                "\nWhich door do you choose?")
            red_blue_or_yellow = input().lower().strip()
            if red_blue_or_yellow == "red":
                print("As you open the red door, a wall of fire erupts from within."
                    "\nYou have been burned by flames. Game Over.")
            elif red_blue_or_yellow == "blue":
                print("You open the blue door and find a room filled with hungry beasts."
                    "\nThe beasts attack. Game Over.")
            elif red_blue_or_yellow == "yellow":
                print("The yellow door creaks open to reveal a chamber overflowing with "
                    "gold, jewels, and ancient treasures."
                    "\nIn the center of the room sits the legendary treasure chest."
                    "\nCongratulations! You found the treasure! You Win!")
            else:
                print("You have typed a wrong input. Try Again.")
        else:
            print("You have typed a wrong input. Try Again.")
    elif left_right == "right":
        print("You took the right path and fell into a hidden trap. Game Over.")
    else:
        print("You have typed a wrong input. Try Again.")

    exit_or_rerun = input("Type \"exit\" to exit the program or type \"rerun\" to rerun the program.\n")
    os.system('cls')
    if exit_or_rerun == "exit":
        print("Bye")
    elif exit_or_rerun == "rerun":
        treasure_hunt()

treasure_hunt()