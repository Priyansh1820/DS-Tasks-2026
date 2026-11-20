"""
Accept 3 numbers from user

"""

num1 = int(input("Enter your number 1: "))
num2 = int(input("Enter your number 2: "))
num3 = int(input("Enter your number 3: "))

if num1 > num2:
    if num1 > num3:
        print("Number 1 is the biggest number")
    else:
        print("Number 3 is the biggest number")
else:
    if num2 > num3:
        print("Number 2 is the biggest number")
    else:
        print("Number 3 is the biggest number")
