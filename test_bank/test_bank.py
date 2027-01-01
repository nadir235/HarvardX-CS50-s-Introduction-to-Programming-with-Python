import bank
from bank import value

def test_exact_hello():
    assert value("hello") == 0
    assert value("Hello") == 0
    assert value("HELLO there") == 0

def test_h_but_not_hello():
    assert value("hi") == 20
    assert value("hey") == 20
    assert value("Hola") == 20

def test_other_greetings():
    assert value("good morning") == 100
    assert value("What's up") == 100
    assert value("yo") == 100
