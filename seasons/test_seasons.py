# test_seasons.py

from seasons import minutes_since_birth, number_to_words
from datetime import date, timedelta
import pytest


def test_minutes_since_birth_valid():
    today = date.today()
    one_year_ago = today - timedelta(days=365)
    assert minutes_since_birth(one_year_ago.strftime("%Y-%m-%d")) in [525600, 527040]


def test_minutes_since_birth_invalid_format():
    with pytest.raises(ValueError):
        minutes_since_birth("01-01-2000")  # wrong format


def test_minutes_since_birth_future_date():
    today = date.today()
    future_date = today + timedelta(days=10)
    minutes = minutes_since_birth(future_date.strftime("%Y-%m-%d"))
    assert minutes < 0


def test_number_to_words():
    assert number_to_words(525600) == "Five hundred twenty-five thousand, six hundred minutes"
    assert number_to_words(1000000).startswith("One million")
