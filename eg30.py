#To display from 1 to 100 in one single line

for i in range(1,101):
    if i%10 == 0:
        print(i)
    else:
        print(i, end = ' ')
