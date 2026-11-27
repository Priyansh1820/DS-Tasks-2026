"""
Learning to create a nested dictionary
Expected Output:

students = {
    101:
        {
            "name": "sds"
            "subject": "Python"
        }
    102:
        {
            "name": "sds"
            "subject": "Python"
        }
    103:
        {
            "name": "sds"
            "subject": "Python"
        }
        
}

"""

main_dict = {}

status = True

while status:
    sub_dict ={}

    roll_nu = int(input("Enter your roll Number: "))
    name = input("Enter your name please: ")
    subject = input("Enter your subject: ")

    sub_dict["name"] = name
    sub_dict["subject"] = subject

    main_dict["roll_no"] = sub_dict 
    
    print(main_dict)
