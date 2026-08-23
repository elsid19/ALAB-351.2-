"""
ALAB 351.2 - Part 2: User Interaction and Input
simple_calculator.py

Asks the user for two numbers and an operator, performs the
calculation, and prints the result. Handles invalid (non-numeric)
input and unsupported operators gracefully.
"""


def get_number(prompt):
    """Ask the user for a number and convert it to a float.

    Returns the float value, or None if the input was not a valid
    number (used to demonstrate basic error handling).
    """
    raw_value = input(prompt)
    try:
        # Try to convert the input from a string to a float
        return float(raw_value)
    except ValueError:
        return None


# 1. Ask the user to input two numbers (two separate input() calls)
first_number = get_number("Enter the first number: ")
second_number = get_number("Enter the second number: ")

# 2. Ask the user to choose an operation
operation = input("Choose an operation (+, -, *, /): ")

# Validate the numeric inputs before doing any math
if first_number is None or second_number is None:
    print("Error: both numbers must be valid numeric values.")
else:
    # 3. Perform the chosen operation using an if-elif-else structure
    if operation == "+":
        result = first_number + second_number
    elif operation == "-":
        result = first_number - second_number
    elif operation == "*":
        result = first_number * second_number
    elif operation == "/":
        if second_number == 0:
            result = None
            print("Error: cannot divide by zero.")
        else:
            result = first_number / second_number
    else:
        result = None
        print(f"Error: '{operation}' is not a supported operation.")

    # 4. Print the result in a user-friendly way
    if result is not None:
        print(f"{first_number} {operation} {second_number} = {result}")
