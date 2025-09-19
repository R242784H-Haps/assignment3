"""
Write a program that:
I. Uses regular expressions to extract all email addresses from a given text.
II. Uses regular expressions to validate a date in the format "YYYY-MM-DD".
III. Uses regular expressions to replace all occurrences of a word with another word in
a string.
IV. Use regular expressions to split a string by all non-alphanumeric characters.
"""

import re

# Sample text
text = """
Contact us at support@linkedin.com or sales@abc.org.
Our launch date is 2025-08-30.
Please replace the word 'apple' with 'orange' in this apple pie recipe.
Special characters! Should split: apple, orange; banana.
"""

# I. Extract all email addresses
emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', text)
print("Extracted emails:", emails)

# II. Validate a date in YYYY-MM-DD format
dates = re.findall(r'\b\d{4}-\d{2}-\d{2}\b', text)
print("Dates in YYYY-MM-DD format:", dates)

# III. Replace all occurrences of a word with another word
replaced_text = re.sub(r'\bapple\b', 'orange', text)
print("\nText after replacement:\n", replaced_text)

# IV. Split a string by all non-alphanumeric characters
split_text = re.split(r'\W+', text)  # \W matches any non-alphanumeric character
# Remove empty strings from the result
split_text = [word for word in split_text if word]
print("\nText split by non-alphanumeric characters:\n", split_text)
