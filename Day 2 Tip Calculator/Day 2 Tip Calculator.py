import os

def tip_calculator():
    print("Welcome to the tip calculator!")
    bill = float(input("What was the total bill? ₹"))
    tip = float(input("What percentage tip would you like to give? 10 12 15 "))
    people = int(input("How many people to split the bill? "))
    tip_percentage = tip / 100
    final_bill = (bill * tip_percentage) + bill
    bill_per_person = final_bill / people
    print(f"Each person should pay: ₹{round(bill_per_person, 2)}")

    exit_or_rerun = input("Type \"exit\" to exit the program or type \"rerun\" to rerun the program.\n")
    os.system('cls')
    if exit_or_rerun == "exit":
        print("Bye")
    elif exit_or_rerun == "rerun":
        tip_calculator()

tip_calculator()