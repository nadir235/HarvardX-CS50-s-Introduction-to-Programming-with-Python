import math

def main():
    print("Welcome to the Scientific Calculator!")
    while True:
        print("\nSelect an operation:")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Power")
        print("6. Square Root")
        print("7. Logarithm (base 10)")
        print("8. Exit")

        choice = input("Enter your choice (1-8): ")

        if choice == "8":
            print("Exiting calculator. Goodbye!")
            break

        try:
            if choice in ["1", "2", "3", "4", "5"]:
                x = float(input("Enter first number: "))
                y = float(input("Enter second number: "))
            elif choice in ["6", "7"]:
                x = float(input("Enter number: "))
        except ValueError:
            print("Invalid input. Please enter numeric values.")
            continue

        if choice == "1":
            print("Result:", add(x, y))
        elif choice == "2":
            print("Result:", subtract(x, y))
        elif choice == "3":
            print("Result:", multiply(x, y))
        elif choice == "4":
            print("Result:", divide(x, y))
        elif choice == "5":
            print("Result:", power(x, y))
        elif choice == "6":
            print("Result:", sqrt(x))
        elif choice == "7":
            print("Result:", log10(x))
        else:
            print("Invalid choice. Please select from 1 to 8.")

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Division by zero"
    return x / y

def power(x, y):
    return x ** y

def sqrt(x):
    if x < 0:
        return "Error: Cannot compute square root of negative number"
    return math.sqrt(x)

def log10(x):
    if x <= 0:
        return "Error: Logarithm undefined for non-positive numbers"
    return math.log10(x)
