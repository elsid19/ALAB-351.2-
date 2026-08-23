"""
ALAB 351.2 - Part 1: Python Basics and Output
types_and_vars.py

Demonstrates data types, variables, arithmetic operators, and
string concatenation/formatting.
"""

# 1. Declare a variable to hold a name (string)
name = "Sidi"

# 2. Declare a variable to hold an age (integer)
age = 28

# 3. Declare a variable to hold a height in meters (float)
height = 1.75

# 4. Print an introduction sentence using an f-string (uses the variables
#    above instead of hardcoding the values)
print(f"Hello, my name is {name}. I am {age} years old and {height} meters tall.")

# --- Arithmetic operators demo ---

# Calculate what the age will be in 5 years using the '+' operator
age_in_5_years = age + 5
print(f"In 5 years, I will be {age_in_5_years} years old.")

# Calculate the area of a rectangle using the '*' operator
width = 5.5
height_rect = 2
area = width * height_rect
print(f"The area of a {width} x {height_rect} rectangle is {area}.")

# Demonstrate a couple more arithmetic operators: subtraction and
# floor division, plus the modulus operator
years_since_10 = age - 10          # subtraction
decades_lived = age // 10          # floor division
remainder_years = age % 10         # modulus
print(f"{years_since_10} years have passed since I was 10.")
print(f"I have lived through {decades_lived} full decades, "
      f"with {remainder_years} extra year(s).")

# --- String concatenation / repetition demo ---

# String concatenation with '+'
greeting = "Hello, " + name + "!"
print(greeting)

# String repetition with '*'
cheer = "Hooray! " * 3
print(cheer)
