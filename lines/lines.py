# lines.py

import sys
import os

def main():
    # Check for correct number of command-line arguments
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")

    filename = sys.argv[1]

    # Check file extension
    if not filename.endswith(".py"):
        sys.exit("Not a Python file")

    # Try opening the file
    if not os.path.exists(filename):
        sys.exit("File does not exist")

    try:
        with open(filename, "r") as file:
            count = 0
            for line in file:
                stripped = line.lstrip()

                # Ignore blank lines
                if stripped == "" or stripped == "\n":
                    continue

                # Ignore comment lines
                if stripped.startswith("#"):
                    continue

                # Otherwise, count as a line of code
                count += 1

        print(count)

    except FileNotFoundError:
        sys.exit("File does not exist")


if __name__ == "__main__":
    main()

