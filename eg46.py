# To change the value in tuple as it is immutable there is a way around where we can change the
#tuple to list and complete any changes we have to make and change the list to tuple afterwards

t = (1,2,3,4,5,6,6)

l1 = list(t)
l1[0] = 23
t = tuple(l1)
print(t)


