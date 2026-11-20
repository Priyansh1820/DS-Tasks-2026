l1 = [12,34,45,56,67,232]

#Different properties that we can use with the lists

print(max(l1))
print(min(l1))
print(sum(l1))

#If we want to sort it out ascending manner
l1.sort()

#If we want to sort it out in the descending manner

l1.sort(reverse=True)

"""
How to remove a value which we dont know the index position we can use pop for that as well
"""

index_value = l1.index(12)
l1.pop(index_value)

print(l1)

"""
Clear is used to clear all the element from the list. It will completely empty the list with no values
"""

l1.clear()
print(l1)

#To delete the list we can use del function which will delete the list from the memory
del l1
