
import sys
import csv
from tabulate import tabulate
import os

def main():
    # Check for correct number of command-line arguments
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")

    filename = sys.argv[1]

    # Check for .csv extension
    if not filename.endswith(".csv"):
        sys.exit("Not a CSV file")

    # Try to open the file
    try:
        with open(filename, "r") as file:
            reader = csv.reader(file)
            table = list(reader)
            print(tabulate(table[1:], headers=table[0], tablefmt="grid"))
    except FileNotFoundError:
        sys.exit("File does not exist")

if __name__ == "__main__":
    main()
