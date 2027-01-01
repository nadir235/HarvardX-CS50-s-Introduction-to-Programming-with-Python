

def main():
    text = input("Input: ")
    print("Output: ", end="")

    vowels = "aeiouAEIOU"

    for c in text:
        if c not in vowels:
            print(c, end="")
    print()

if __name__ == "__main__":
    main()
