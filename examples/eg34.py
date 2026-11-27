"""
continue: skip the current statement if not necessary for the loop of the statement

syntax: continue

"""
for i in range(1,6):
    if i == 3:
        continue
    print(i)
