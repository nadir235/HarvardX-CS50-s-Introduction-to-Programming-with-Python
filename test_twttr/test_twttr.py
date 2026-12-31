import twttr
from twttr import shorten
def test_lowercase_vowels():
    assert shorten("hello") == "hll"

def test_uppercase_vowels():
    assert shorten("HELLO") == "HLL"

def test_mixed_case():
    assert shorten("HeLLo") == "HLL"

def test_no_vowels():
    assert shorten("rhythm") == "rhythm"

def test_only_vowels():
    assert shorten("aeiouAEIOU") == ""

def test_numbers_and_symbols():
    assert shorten("CS50!") == "CS50!"

def test_sentence():
    assert shorten("Twitter is fun!") == "Twttr s fn!"
