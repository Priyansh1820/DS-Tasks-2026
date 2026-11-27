"""
name = "Priyansh"
age = 23
height = 173.5
spotify = True

print(type(name))
print(type(age))
print(type(height))
print(type(spotify))
"""

#2
def total_cart_amount(prices):
    total_price = 0
    for i in prices:
        total_price += prices[i]
    return total_price


#3
cricket_score = int(input("Please enter your score: "))

if cricket_score>50:
    print('Half-Century!')
else:
    print('Keep going!')


#4
is_premium = 'True'

# Compare the string to 'True'
is_premium_bool = (is_premium == 'True')
print(is_premium_bool)       
print(type(is_premium_bool)) 

