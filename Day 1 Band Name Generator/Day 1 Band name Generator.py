import os

def band_name_generator():
    print("Welcome to the Band Name Generator.")
    print("What's the name of the city you grew up in?")
    city = input()
    print("What's your pet's name?")
    pet = input()
    print("Your band name could be: " + city + " " + pet + ".")
    
    exit_or_rerun = input("Type \"exit\" to exit the program or type \"rerun\" to rerun the program.\n")
    os.system('cls')
    if exit_or_rerun == "exit":
        print("Bye")
    elif exit_or_rerun == "rerun":
        band_name_generator()

band_name_generator()
