"""
ALAB 351.2 - Bonus: String Fun
string_fun.py

Prompts the user for a word and demonstrates a few string
operations: length, uppercase conversion, and repetition.
"""

# Prompt the user for a word
word = input("Enter a word: ")

# Print the length of the word
print(f"Length of the word: {len(word)}")

# Print the word in all uppercase
print(f"Uppercase: {word.upper()}")

# Print the word repeated 3 times, on separate lines
print("Repeated 3 times:")
print((word + "\n") * 3, end="")
