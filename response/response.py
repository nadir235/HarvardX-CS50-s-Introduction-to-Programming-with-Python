from validator_collection import validators, errors

def main():
    email = input("Email: ")
    try:
        # Validate email syntax only
        validators.email(email, allow_empty=False)
        print("Valid")
    except errors.InvalidEmailError:
        print("Invalid")
    except Exception:
        print("Invalid")

if __name__ == "__main__":
    main()
