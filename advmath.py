# find sum of all even numbers upto 50

def sumofeven(start, end):
    sumofevn = 0
    for start in range(end+1):
        if start % 2 == 0:
            sumofevn += start
    return sumofevn

# clacualate the sum of odd number upto 10 numbers using while loop.

def sumofodd(start, end):
    sumofod = 0
    for start in range(end+1):
        if start % 2 != 0:
            sumofod += start
    return sumofod

# check a number is prime or not

def primenum(num):
    count  = 0
    for i in range(1,num+1):
        if num % i == 0:
            count += 1

    if count == 2:
        return True
    else:
        return False
