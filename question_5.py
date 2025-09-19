"""
Write a Python program that uses a lambda function and the map function to
convert a list of temperatures in Celsius to Fahrenheit. The formula for conversion is
F = C * 9/5 + 32. Include a sample list of Celsius temperatures and print the
converted list.
"""

# Sample list of Celsius temperatures
celsius_temps = [0, 20, 37, 100]

# Convert to Fahrenheit using map and lambda
fahrenheit_temps = list(map(lambda c: c * 9/5 + 32, celsius_temps))

# Print the converted list
print("Celsius:", celsius_temps)
print("Fahrenheit:", fahrenheit_temps)
