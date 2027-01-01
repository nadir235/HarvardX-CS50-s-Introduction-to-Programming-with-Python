# seasons.py

from datetime import date, datetime
import sys
import inflect


def main():
    birth_str = input("Date of Birth: ")
    try:
        minutes = minutes_since_birth(birth_str)
    except ValueError:
        sys.exit("Invalid date")

    print(number_to_words(minutes))


def minutes_since_birth(birth_str: str) -> int:
    """
    Takes a date string in YYYY-MM-DD format
    Returns the number of minutes from that date at midnight until today at midnight
    Raises ValueError if format is invalid
    """
    try:
        birthdate = datetime.strptime(birth_str, "%Y-%m-%d").date()
    except ValueError:
        raise ValueError("Invalid date format")

    today = date.today()
    delta = today - birthdate
    minutes = delta.days * 24 * 60
    return round(minutes)


def number_to_words(n: int) -> str:
    """
    Converts an integer n into English words without 'and',
    followed by the word 'minutes'
    """
    p = inflect.engine()
    words = p.number_to_words(n, andword="")
    return f"{words.capitalize()} minutes"


if __name__ == "__main__":
    main()

