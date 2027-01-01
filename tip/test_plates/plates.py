def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s: str) -> bool:
    # Rule 2: Length between 2 and 6
    if not (2 <= len(s) <= 6):
        return False

    # Rule 1: Must start with at least two letters
    if not (s[0].isalpha() and s[1].isalpha()):
        return False

    # Rule 5: Only alphanumeric allowed
    if not s.isalnum():
        return False

    # Rule 3 & 4: Numbers must come at end, no leading zero
    for i, ch in enumerate(s):
        if ch.isdigit():
            # First number cannot be '0'
            if ch == '0':
                return False
            # All following must be digits
            if not s[i:].isdigit():
                return False
            break

    return True


if __name__ == "__main__":
    main()
