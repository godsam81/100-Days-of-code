from art import logo
import os 


# TODO-4: Compare bids in dictionary
def blind_auction():
    print(logo)
    game_over = False
    bidder_information = {}

    def compare_bid():
        highest_bidder = ""
        highest_bid = 0
        is_or_are = ""
        winner_or_winners = ""
        for key in bidder_information:
            if bidder_information[key] > highest_bid:
                highest_bidder = key
                highest_bid = bidder_information[key]
                is_or_are = "is"
                winner_or_winners = "winner"
                
            elif bidder_information[key] == highest_bid:
                highest_bidder += " and " + key
                is_or_are = "are"
                winner_or_winners = "winners"

        print(f"The {winner_or_winners} {is_or_are} {highest_bidder} with a bid of ₹{highest_bid}")

        exit_or_rerun = input("Type \"exit\" to exit the program or type \"rerun\" to rerun the program.\n")
        os.system('cls')
        if exit_or_rerun == "exit":
            print("Bye")
        elif exit_or_rerun == "rerun":
            blind_auction()

    # TODO-1: Ask the user for input

    while not game_over:
        bidder_name = input("What is your name?: ")
        bid = int(input("What is your bid?: ₹"))

    # TODO-2: Save data into dictionary {name: price}

        bidder_information[bidder_name] = bid

    # TODO-3: Whether if new bids need to be added

        yes_or_no = input("Are there any other bidders? Type 'yes or 'no'.\n").lower()
        if yes_or_no == "no":
            game_over = True
            compare_bid()

        elif yes_or_no == "yes":
            os.system("cls")
            print(logo)
            game_over = False


blind_auction()




