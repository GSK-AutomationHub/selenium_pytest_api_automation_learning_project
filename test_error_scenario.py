import pytest


def test_addition(num1, num2):
    return num1 + num2

def test_substraction(num1, num2):
    if num1 > num2:
        return num1 - num2
    elif num2 > num1:
        return num2 - num1
    else:
        return 0

def test_division(num1, num2):
    if num2 == 0:
        raise ZeroDivisionError("Denominator should not be zero for Division Calculation")
    else:
        return num1 / num2

def test_runner():
    test_division(10, 0)