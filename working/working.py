import re
import sys

def main():
    print(convert(input("Hours: ")))

def convert(s):
    # Match formats like "9 AM to 5 PM", "9:00 AM to 5:00 PM", etc.
    pattern = r"^(\d{1,2})(?::(\d{2}))? (AM|PM) to (\d{1,2})(?::(\d{2}))? (AM|PM)$"
    match = re.search(pattern, s)
    if not match:
        raise ValueError("Invalid format")

    h1, m1, p1, h2, m2, p2 = match.groups()

    h1 = int(h1)
    h2 = int(h2)
    m1 = int(m1) if m1 else 0
    m2 = int(m2) if m2 else 0

    if not (1 <= h1 <= 12 and 0 <= m1 < 60 and 1 <= h2 <= 12 and 0 <= m2 < 60):
        raise ValueError("Invalid time")

    def to_24_hour(hour, minute, period):
        if period == "AM":
            hour = 0 if hour == 12 else hour
        else:
            hour = 12 if hour == 12 else hour + 12
        return f"{hour:02}:{minute:02}"

    return f"{to_24_hour(h1, m1, p1)} to {to_24_hour(h2, m2, p2)}"

if __name__ == "__main__":
    main()
