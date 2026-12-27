from day_32 import add, subtract, multiply, division

def test_add():
    assert add(2, 3) == 5

def test_subtract():
    assert subtract(4, 10) == 6

def test_multipy():
    assert multiply(3, 5) == 15

def test_division():
    assert division(15, 45) == 3