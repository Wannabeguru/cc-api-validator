"""
logging utilities masks sensitive credit card info
"""
import logging
import sys

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)],
)

logger = logging.getLogger("credit-card-validator")


def mask_card_number(card_number: str) -> str:
    """
    mask all but the last 4 digits of a card number for secure logging

    Args:
        card_number: the full card number

    Returns:
        masked card number showing only the last 4 digits

    Example:
        >>> mask_card_number("4111111111111111")
        '************1111'
        >>> mask_card_number("378282246310005")
        '***********0005'
    """
    if len(card_number) <= 4:
        return "*" * len(card_number)

    last_four = card_number[-4:]
    masked_part = "*" * (len(card_number) - 4)
    return f"{masked_part}{last_four}"


def log_validation_request(card_number: str, is_valid: bool, scheme: str) -> None:
    """
    log a validation request with masked card number.

    Args:
        card_number: the card number to mask
        is_valid: whether the card passed validation
        scheme: the detected card scheme
    """
    masked = mask_card_number(card_number)
    logger.info(
        f"Validation request - Card: {masked}, Valid: {is_valid}, Scheme: {scheme}"
    )
