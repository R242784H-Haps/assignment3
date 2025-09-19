"""
Create a function called divide_numbers that takes two parameters, numerator and
denominator. Use a try block to handle:
Division by zero (ZeroDivisionError).
Invalid input types (TypeError).
The function should return the result of the division if successful, and print an
appropriate error message for each exception.
"""

def divide_numbers(numerator, denominator):
    try:
        result = numerator / denominator
        return result
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")
    except TypeError:
        print("Error: Both numerator and denominator must be numbers.")


# Example usage
print(divide_numbers(10, 2))    # Output: 5.0
print(divide_numbers(10, 0))    # Output: Error: Cannot divide by zero.
print(divide_numbers(10, "a"))  # Output: Error: Both numerator and denominator must be numbers.
