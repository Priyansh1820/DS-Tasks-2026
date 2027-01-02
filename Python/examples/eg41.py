s1 = "abcba"

print(s1[::1])
print(s1[::-1])

#Check if string is pallindrome or not
#Pallindrome is if string is same from front and back

rev = s1[::-1]
if s1 == rev:
    print("String is pallindrome")
else:
    print("Not a pallindrome")


