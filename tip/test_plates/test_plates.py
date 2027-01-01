import plates
from plates import is_valid

def test_length():
    assert is_valid("CS") == True   # minimum valid length
    assert is_valid("CS50") == True
    assert is_valid("C") == False   # too short
    assert is_valid("COMPSCI") == False  # too long

def test_starting_letters():
    assert is_valid("CS50") == True
    assert is_valid("C50") == False   # only one starting letter
    assert is_valid("50CS") == False  # starts with numbers

def test_numbers():
    assert is_valid("CS50") == True
    assert is_valid("CS05") == False  # leading zero in number
    assert is_valid("CS50A") == False # number not at end
    assert is_valid("CS123") == True  # valid ending numbers

def test_alphanumeric_only():
    assert is_valid("CS50!") == False # special char
    assert is_valid("HELLO.") == False
    assert is_valid("HI THERE") == False
    assert is_valid("ABC123") == True
