"""
Write a Python program that uses the random module to generate a list of 10
random integers between 1 and 100. Then, calculate and print the average of the
generated numbers. Use appropriate functions to achieve this.
"""

import random

def calculate_average(numbers):
    return sum(numbers) / len(numbers) if numbers else 0

# Generate a list of 10 random integers between 1 and 100
random_numbers = [random.randint(1, 100) for _ in range(10)]
print("Random numbers:", random_numbers)

# Calculate and print the average
average = calculate_average(random_numbers)
print("Average:", average)
