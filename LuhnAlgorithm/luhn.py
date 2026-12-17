"""Check the Luhn checksum of a 16-digit test number."""


def check_luhn(number: str) -> bool:
    """Raise ValueError for malformed input, otherwise return the checksum result."""
    if len(number) != 16 or not number.isdecimal():
        raise ValueError("Invalid Input")

    total = 0
    for i, character in enumerate(number):
        digit = int(character)
        # For 16 digits, the first doubled digit has index 0.
        if i % 2 == 0:
            digit *= 2
            if digit > 9:
                digit -= 9
        total += digit

    return total % 10 == 0


if __name__ == "__main__":
    number = input("Enter a 16-digit test number: ")
    try:
        print("YES" if check_luhn(number) else "NO")
    except ValueError as error:
        print(error)