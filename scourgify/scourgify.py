import sys
import csv

def main():
    # Check for correct number of command-line arguments
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    try:
        with open(input_file, "r") as infile:
            reader = csv.DictReader(infile)
            students = []

            for row in reader:
                try:
                    last, first = row["name"].split(", ")
                    students.append({
                        "first": first,
                        "last": last,
                        "house": row["house"]
                    })
                except ValueError:
                    sys.exit("Invalid name format in input file")

        with open(output_file, "w", newline="") as outfile:
            writer = csv.DictWriter(outfile, fieldnames=["first", "last", "house"])
            writer.writeheader()
            for student in students:
                writer.writerow(student)

    except FileNotFoundError:
        sys.exit(f"Could not read {input_file}")

if __name__ == "__main__":
    main()
