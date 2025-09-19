"""
Create a Python script that writes a list of names to a file called names.txt. Each
name should be on a new line. Then, read the file and print each name to the
console. Use the with statement to handle file operations and ensure the file is
properly closed.
"""

# List of names
names = ["Alice", "Clive", "Adrian", "Chipo", "Ethan"]

# Write names to a file with logs
print("Writing names to names.txt...")
with open("names.txt", "w", encoding="utf-8") as file:
    for name in names:
        file.write(name + "\n")
        print(f"Written: {name}")
print("Finished writing.\n")

# Read names from the file with logs
print("Reading names from names.txt...")
with open("names.txt", "r", encoding="utf-8") as file:
    for line in file:
        name = line.strip()
        print(f"Read: {name}")
print("Finished reading.")
