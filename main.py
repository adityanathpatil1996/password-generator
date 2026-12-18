import secrets
import string


def generate_password(length):

    password = [
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.digits),
        secrets.choice(string.punctuation)
    ]

    for _ in range(length - 4):
        password.append(secrets.choice(string.ascii_letters +
                        string.digits + string.punctuation))

    secrets.SystemRandom().shuffle(password)

    return "".join(password)


def main():
    try:
        length = int(input("Enter the length of password (minimum 4))"))

        if length < 4:
            raise ValueError("Length is less than 4")

        password = generate_password(length)
        print(f"Generated Password: {password}")

    except ValueError as e:
        print("Error: ", e)


if __name__ == "__main__":
    main()
