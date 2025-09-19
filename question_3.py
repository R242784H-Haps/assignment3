"""
Write a program that handles user input for a number. Use a try block to catch any
ValueError exceptions that may occur if the user inputs an invalid number. Print an
error message and prompt the user to enter a valid number again
"""

while True:
    try:
        user_input = input("Enter a number: ")
        number = float(user_input)  # Attempt to convert input to a number
        print(f"You entered: {number}")
        break  # Exit the loop if input is valid
    except ValueError:
        print("Invalid input. Please enter a valid number.")
