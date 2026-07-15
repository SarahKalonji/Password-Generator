import random
import string


def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ""

    for _ in range(length):
        password += random.choice(characters)

    return password


def main():
    print("=== Password Generator ===")

    while True:
        try:
            length = int(input("Enter the password length: "))

            if length < 4:
                print("Please enter a number greater than or equal to 4.")
                continue

            break

        except ValueError:
            print("Please enter a valid number.")

    password = generate_password(length)

    print("\nYour generated password is:")
    print(password)


if __name__ == "__main__":
    main()
