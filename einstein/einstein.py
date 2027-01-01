def main():
    # Prompt user for mass
    m = int(input("Mass (kg): "))

    # Speed of light in meters per second
    c = 300000000

    # Energy formula
    E = m * (c ** 2)

    # Output result
    print(E)


if __name__ == "__main__":
    main()
