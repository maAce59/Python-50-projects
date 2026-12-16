import getpass
import string
import secrets


def check_password(password):
    return {
        "Minimum 8 characters": len(password) >= 8,
        "At least one lower case": any(c.islower() for c in password),
        "At least one upper case": any(c.isupper() for c in password),
        "At least one digit": any(c.isdigit() for c in password),
        "At least one punctuation": any(c in string.punctuation for c in password)
    }


def generating_password(length=16):
    if length < 8:
        raise ValueError("Minimum length is 8")

    bucket = string.ascii_letters + string.punctuation + string.digits

    while True:
        password = "".join(secrets.choice(bucket) for _ in range(length))

        if all(check_password(password).values()):
            return password


def menu():
    while True:
        userInput = getpass.getpass("Enter your password: ")

        garo_chha = check_password(userInput)

        if all(garo_chha.values()):
            print("All password requirements satisfied!")
            break

        else:
            print("\nWeak password! Please try again.")

            for eta, uta in garo_chha.items():
                status = "✅" if uta else "❌"
                print(f"[{status}] {eta}")

            print(f"\nSuggested password: {generating_password()}")


menu()