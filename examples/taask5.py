"""
Accept 5 numbers from user and addition performance
"""

totalnum = 0

for i in range(1,6):
    num = int(input("Enter a number: "))
    totalnum += num

print(totalnum)