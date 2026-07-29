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
def multiply (a,b):
    return a*b
def divide (a,b):
    try:
        return a/b
    except ZeroDivisionError:
def logarithm (a,b):
    return a*math.log(b)
def exponential (a,b):
    return a**b


