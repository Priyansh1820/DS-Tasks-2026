"""
Nested if statement: When we want to call multiple condition inside the another if statements
its called nested if statement.

syntax:

if condition:
    statement
    if condition:
        statement
    else:
        statement

else:
    statement
    if condition:
        statement
    else:
        statement
"""

db_email = "admin@gmail.com"
db_password = "123456"
db_username = "admin"

u_email = input("Enter your email: ")
u_password = input("Enter your password: ")

if u_email == db_email:
    if u_password == db_password:
        print(f"Welcome {db_username}")
    else:
        print("Invalid Password")
else:
    print("Invalid email")
    