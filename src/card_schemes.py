"""
Credit card scheme detection based on card number prefixes.

References:
- visa: starts with 4
- mastercard: starts with 51-55 or 2221-2720
- amex: starts with 34 or 37
- discover: starts with 6011, 622126-622925, 644-649, or 65
"""


def detect_card_scheme(card_number: str) -> str:
    """
    detect the card scheme (brand) based on the card number prefix.

    Args:
        card_number: cleaned card number string (digits only)

    Returns:
        the card scheme name ('visa', 'mastercard', 'amex', 'discover') or 'unknown'

    Example:
        >>> detect_card_scheme("4111111111111111")
        'visa'
        >>> detect_card_scheme("5500000000000004")
        'mastercard'
        >>> detect_card_scheme("378282246310005")
        'amex'
    """
    if not card_number or not card_number.isdigit():
        return "unknown"

    # Visa: starts with 4
    if card_number.startswith("4"):
        return "visa"

    # American Express: starts with 34 or 37
    if card_number.startswith(("34", "37")):
        return "amex"

    # Mastercard: starts with 51-55 or 2221-2720
    if len(card_number) >= 2:
        first_two = card_number[:2]
        if first_two in ["51", "52", "53", "54", "55"]:
            return "mastercard"

    if len(card_number) >= 4:
        first_four = int(card_number[:4])
        if 2221 <= first_four <= 2720:
            return "mastercard"

    # Discover: starts with 6011, 622126-622925, 644-649, or 65
    if card_number.startswith("6011") or card_number.startswith("65"):
        return "discover"

    if len(card_number) >= 3:
        first_three = int(card_number[:3])
        if 644 <= first_three <= 649:
            return "discover"

    if len(card_number) >= 6:
        first_six = int(card_number[:6])
        if 622126 <= first_six <= 622925:
            return "discover"

    return "unknown"
