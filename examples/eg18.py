"""
elif statement: for multiple statement

syntax:

if condition:
    statement
elif condition:
    statement
elif condition:
    statement
else:
    statement
"""

number = int(input("Enter a number: "))

if number >= 10 and number <= 20:
    print("Number is between 10 to 20")
elif number >=21 and number <=30:
    print("Number between 20 to 30")
else:
    print("Number out of range")