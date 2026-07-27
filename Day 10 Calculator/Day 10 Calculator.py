from art import logo
from os import system

# this function adds the value of two numbers.
def add(n1, n2):
    if n1 == "Infinity":
        return "Infinity"
    return n1 + n2

# this function subtracts the value of two numbers.
def subtract(n1, n2):
    if n1 == "Infinity":
        return "Infinity"
    return n1 - n2

# this function multiples the value of two numbers.
def multiply(n1, n2):
    if n1 == "Infinity":
        return "Infinity"
    return n1 * n2

# this function divides the value of two numbers.
def divide(n1, n2):
    if n2 == 0:
        return "Infinity"
    return n1 / n2

# this function ask the user for the first number.
def first_number_selector():
    print(logo)
    first_number = float(input("What's the first number?: "))
    operation_and_second_number(first_number)

# this function ask the user for the second number.
def operation_and_second_number(first_number_1):
    for symbol in operations_dictionary:
        print(symbol)
    select_operation = input("Pick an operation: ")

    second_number = float(input("What's the second number?: "))
    calculate(first_number_1, select_operation, second_number)

# this function calculate the operations asked by the user.
def calculate(first_number, operation, second_number):
    result = operations_dictionary[operation](first_number, second_number)
    print(f"{first_number} {operation} {second_number} = {result}")
    choice = input(f"Type 'y' to continue calculating with {result}, type 'n' to start a new calculation or type \"exit\" to exit: ").lower()

    if choice == "y":
        operation_and_second_number(result)
    elif choice == "n":
        system("cls")
        first_number_selector()
    elif choice == "exit":
        print("Bye")


operations_dictionary = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
}
first_number_selector()


