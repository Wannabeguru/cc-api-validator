"""
Luhn algorithm implementation for credit card validation

the Luhn algorithm is a checksum formula used to validate credit card numbers.
"""


def validate_luhn(card_number: str) -> bool:
    """
    validate a credit card number using the Luhn algorithm.

    algorithm steps:
    1. start from right most digit double every second digit
    2. if doubling results in a number >= 10, subtract 9
    3. sum all the digits
    4. ff the total modulo 10 equals 0, the number is valid

    Args:
        card_number: string containing only digits that should be pre cleaned

    Returns:
        true if the card number is valid according to Luhn algorithm, False otherwise

    Example:
        >>> validate_luhn("4539148803436467")
        True
        >>> validate_luhn("4539148803436468")
        False
    """
    if not card_number or not card_number.isdigit():
        return False

    # Convert to list of integers, reversed for easier processing
    digits = [int(d) for d in card_number]

    # Starting from the rightmost digit (index 0 after reversal is actually the rightmost),
    # double every second digit (indices 1, 3, 5, ... when processing right to left)
    checksum = 0

    for i, digit in enumerate(reversed(digits)):
        if i % 2 == 0:
            # odd position from the right (1st, 3rd, 5th...) - don't double
            checksum += digit
        else:
            # even position from the right (2nd, 4th, 6th...) - double it
            doubled = digit * 2
            # if doubled value is >= 10, subtract 9 (equivalent to summing the digits)
            if doubled >= 10:
                doubled -= 9
            checksum += doubled

    return checksum % 10 == 0


def clean_card_number(card_number: str) -> str:
    """
    remove spaces and dashes from a card number string.

    Args:
        card_number: raw card number string that may contain spaces or dashes

    Returns:
        cleaned string with only digits

    Example:
        >>> clean_card_number("4111 1111 1111 1111")
        "4111111111111111"
        >>> clean_card_number("4111-1111-1111-1111")
        "4111111111111111"
    """
    return card_number.replace(" ", "").replace("-", "")


def is_valid_length(card_number: str) -> bool:
    """
    check if the card number length is within valid range (12-19 digits)

    Args:
        card_number: card number string (should be cleaned)

    Returns:
        true if length is between 12 and 19 digits (inclusive) false otherwise
    """
    return 12 <= len(card_number) <= 19
