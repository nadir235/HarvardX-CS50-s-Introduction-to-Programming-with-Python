def main():
    camel_case = input("camelCase: ")
    print("snake_case:", convert_to_snake(camel_case))

def convert_to_snake(name):
    snake = ""
    for c in name:
        if c.isupper():
            snake += "_" + c.lower()
        else:
            snake += c
    return snake

if __name__ == "__main__":
    main()
