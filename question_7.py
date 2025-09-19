"""
Define a custom exception class called NegativeNumberError that inherits from the
built-in Exception class. Write a function check_positive that raises this exception if
a given number is negative.
"""

# Custom exception class
class NegativeNumberError(Exception):
    """Exception raised when a negative number is encountered."""
    pass


# Function that checks if a number is positive
def check_positive(number):
    if number < 0:
        raise NegativeNumberError(f"Negative number encountered: {number}")
    return f"{number} is positive."


# Example usage
try:
    print(check_positive(10))   # 10 is positive.
    print(check_positive(-5))   # Raises NegativeNumberError
except NegativeNumberError as e:
    print("Error:", e)
