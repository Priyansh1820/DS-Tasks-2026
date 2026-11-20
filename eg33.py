"""
Jumping statements are used to jump the loops

There are 3 types of jumping statements

break, continue, pass

break: break the loop
syntax: break

continue: skip the statement
syntax: continue

pass: nothing to display
syntax: pass

"""
for i in range(1,6):
    num = input("Enter a number: ")
    if num is not int:
        print('Please enter a integer')
        break
    print(f'{num} is a valid number')

