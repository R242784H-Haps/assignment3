"""
Write a Python function named classify_number that takes an integer as input and
returns:
"Positive" if the number is greater than zero.
"Negative" if the number is less than zero.
"Zero" if the number is zero.
Use a while loop to repeatedly prompt the user for a number until they enter a valid
integer.
"""

def classify_number(n: int) -> str:
    if n > 0:
        return "Positive"
    elif n < 0:
        return "Negative"
    else:
        return "Zero"


# Keep asking until user enters a valid integer
while True:
    user_input = input("Enter an integer: ")
    try:
        number = int(user_input)  # Try converting input to integer
        print(f"The number {number} is {classify_number(number)}.")
        break  # Exit loop after valid input
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
