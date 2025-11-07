"""
Unit tests for Luhn algorithm
"""
import pytest

from src.luhn import clean_card_number, is_valid_length, validate_luhn


class TestValidateLuhn:
    """Test cases for the validate_luhn function."""

    def test_valid_visa_card(self):
        """Test with a valid Visa card number."""
        assert validate_luhn("4111111111111111") is True

    def test_valid_mastercard(self):
        """Test with a valid Mastercard number."""
        assert validate_luhn("5500000000000004") is True

    def test_valid_amex(self):
        """Test with a valid American Express number."""
        assert validate_luhn("378282246310005") is True

    def test_valid_discover(self):
        """Test with a valid Discover card number."""
        assert validate_luhn("6011111111111117") is True

    def test_valid_example_from_spec(self):
        """Test with the example from the specification: 4539 1488 0343 6467."""
        assert validate_luhn("4539148803436467") is True

    def test_invalid_card_wrong_checksum(self):
        """Test with an invalid card number (wrong checksum)."""
        assert validate_luhn("4111111111111112") is False

    def test_invalid_card_all_zeros(self):
        """Test with all zeros."""
        assert validate_luhn("0000000000000000") is True  #yes this actually passes lunh

    def test_invalid_card_modified_digit(self):
        """Test with a valid card with one digit changed."""
        assert validate_luhn("4539148803436468") is False

    def test_empty_string(self):
        """Test with an empty string."""
        assert validate_luhn("") is False

    def test_non_digit_characters(self):
        """Test with non-digit characters."""
        assert validate_luhn("4111-1111-1111-1111") is False
        assert validate_luhn("4111 1111 1111 1111") is False
        assert validate_luhn("abcd1234efgh5678") is False

    def test_single_digit(self):
        """Test with a single digit."""
        assert validate_luhn("0") is True  # 0 % 10 == 0

    def test_valid_12_digit_card(self):
        """Test with a valid 12-digit card number."""
        # 12 digit num that passes Luhn algorithm
        assert validate_luhn("123456789015") is True

    def test_valid_19_digit_card(self):
        """Test with a valid 19-digit card number."""
        # 19-digit num that passes Luhn algorithm
        assert validate_luhn("6229251234567890124") is True


class TestCleanCardNumber:
    """Test cases for the clean_card_number function."""

    def test_clean_spaces(self):
        """Test removing spaces from card number."""
        assert clean_card_number("4111 1111 1111 1111") == "4111111111111111"

    def test_clean_dashes(self):
        """Test removing dashes from card number."""
        assert clean_card_number("4111-1111-1111-1111") == "4111111111111111"

    def test_clean_mixed_spaces_and_dashes(self):
        """Test removing both spaces and dashes."""
        assert clean_card_number("4111-1111 1111-1111") == "4111111111111111"

    def test_clean_already_clean(self):
        """Test with already clean number."""
        assert clean_card_number("4111111111111111") == "4111111111111111"

    def test_clean_empty_string(self):
        """Test with empty string."""
        assert clean_card_number("") == ""

    def test_clean_multiple_spaces(self):
        """Test with multiple consecutive spaces."""
        assert clean_card_number("4111  1111  1111  1111") == "4111111111111111"


class TestIsValidLength:
    """Test cases for the is_valid_length function."""

    def test_valid_length_12_digits(self):
        """Test minimum valid length (12 digits)."""
        assert is_valid_length("123456789012") is True

    def test_valid_length_16_digits(self):
        """Test common length (16 digits)."""
        assert is_valid_length("1234567890123456") is True

    def test_valid_length_19_digits(self):
        """Test maximum valid length (19 digits)."""
        assert is_valid_length("1234567890123456789") is True

    def test_invalid_length_too_short(self):
        """Test with less than 12 digits."""
        assert is_valid_length("12345678901") is False

    def test_invalid_length_too_long(self):
        """Test with more than 19 digits."""
        assert is_valid_length("12345678901234567890") is False

    def test_invalid_length_empty(self):
        """Test with empty string."""
        assert is_valid_length("") is False

    def test_valid_length_15_digits_amex(self):
        """Test with 15 digits (American Express length)."""
        assert is_valid_length("123456789012345") is True


class TestLuhnIntegration:
    """Integration tests combining cleaning and validation."""

    def test_validate_with_spaces(self):
        """Test validation after cleaning spaces."""
        card = "4539 1488 0343 6467"
        cleaned = clean_card_number(card)
        assert validate_luhn(cleaned) is True

    def test_validate_with_dashes(self):
        """Test validation after cleaning dashes."""
        card = "4111-1111-1111-1111"
        cleaned = clean_card_number(card)
        assert validate_luhn(cleaned) is True

    def test_full_validation_flow(self):
        """Test complete validation flow: clean, check length, validate Luhn."""
        card = "4111 1111 1111 1111"
        cleaned = clean_card_number(card)
        assert is_valid_length(cleaned) is True
        assert validate_luhn(cleaned) is True
