def factorial(num):
    f = 1
    for i in range(1, num + 1):
        f *= i
    return f


def factor(num):
    if num == 1 or num == 0:
        return 1
    else:
        return num * factor(num - 1)