# ===== RANDOM PASSWORD GENERATOR =====

import string
import secrets


def get_length():
    """INPUT: ask user for password length, with validation."""
    while True:
        value = input("Enter password length: ").strip()
        try:
            length = int(value)
            if length <= 0:
                print("Length must be a positive number.\n")
                continue
            return length
        except ValueError:
            print("Invalid input. Please enter a whole number.\n")


def get_yes_no(prompt):
    """INPUT: ask a y/n question, with validation."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("y", "n"):
            return answer == "y"
        print("Please enter 'y' or 'n'.\n")


def generate_password(length, use_special):
    """PROCESS: build a password, guaranteeing at least one digit, then shuffle."""
    letters_digits = string.ascii_letters + string.digits
    characters = letters_digits + string.punctuation if use_special else letters_digits

    # Guarantee at least one digit
    password_chars = [secrets.choice(string.digits)]

    # Fill the rest randomly from the chosen pool
    password_chars += [secrets.choice(characters) for _ in range(length - 1)]

    # Shuffle so the digit isn't always in position 0
    for i in range(len(password_chars) - 1, 0, -1):
        j = secrets.randbelow(i + 1)
        password_chars[i], password_chars[j] = password_chars[j], password_chars[i]

    return "".join(password_chars)


def main():
    length = get_length()
    use_special = get_yes_no("Include special characters? (y/n): ")
    password = generate_password(length, use_special)

    # OUTPUT
    print("\nGenerated Password:")
    print(password)


if __name__ == "__main__":
    main()