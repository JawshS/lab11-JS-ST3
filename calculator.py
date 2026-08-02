# https://github.com/JawshS/lab11-JS-ST3.git
# Partner 1: Sorihya Thessier
# Partner 2: Joshua Stanford


import math

# First example
def add (a,b):
    return a+b
def subtract (a,b):
    return a-b
def logarithm (a,b):
    return math.log(b,a)
def mul(a, b):
    return a*b
def div(a, b):
    if a!=0:
        return b/a
    else:
        raise ZeroDivisionError
def exp(a, b):
    return a**b
def square_root(a):
    if a<0:
        raise ValueError
    else:
        return math.sqrt(a)
def hypotenuse(a,b):
    return math.hypot(a,b)

