from project import add, subtract, multiply, divide, power, sqrt, log10

def test_add():
    assert add(2, 3) == 5

def test_subtract():
    assert subtract(10, 4) == 6

def test_multiply():
    assert multiply(3, 7) == 21

def test_divide():
    assert divide(8, 2) == 4
    assert divide(5, 0) == "Error: Division by zero"

def test_power():
    assert power(2, 3) == 8

def test_sqrt():
    assert sqrt(16) == 4
    assert sqrt(-9) == "Error: Cannot compute square root of negative number"

def test_log10():
    assert log10(1000) == 3
    assert log10(0) == "Error: Logarithm undefined for non-positive numbers"
