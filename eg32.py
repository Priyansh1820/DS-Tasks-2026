status = True
while status:
    number = int(input("Enter a number: " ))
    choice = input("If you want to continue press N for no or press Y for yes: ")

    if choice == 'n' or choice =='no':
        status = False
    elif choice =='y' or choice == 'yes':
        status = True
    else:
        status = False
        print("Invalid choice")

