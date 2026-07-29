"""
calculator.py
- Defines functions used to create a simple calculator

One function per operation, in order.
"""
import math


# First example
def add (a,b):
    return a+b
def subtract (a,b):
    return a-b
def logarithm (a,b):
    try:
        return math.log(b,a)
    except ValueError:
        print("Value Error")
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

