"""
Unit tests for card scheme detection.
"""
import pytest

from src.card_schemes import detect_card_scheme


class TestDetectCardScheme:
    """Test cases for the detect_card_scheme function."""

    def test_visa_starts_with_4(self):
        """Test Visa detection (starts with 4)."""
        assert detect_card_scheme("4111111111111111") == "visa"
        assert detect_card_scheme("4539148803436467") == "visa"
        assert detect_card_scheme("4000000000000000") == "visa"

    def test_mastercard_51_to_55(self):
        """Test Mastercard detection (starts with 51-55)."""
        assert detect_card_scheme("5100000000000000") == "mastercard"
        assert detect_card_scheme("5200000000000000") == "mastercard"
        assert detect_card_scheme("5300000000000000") == "mastercard"
        assert detect_card_scheme("5400000000000000") == "mastercard"
        assert detect_card_scheme("5500000000000004") == "mastercard"

    def test_mastercard_2221_to_2720(self):
        """Test Mastercard detection (starts with 2221-2720)."""
        assert detect_card_scheme("2221000000000000") == "mastercard"
        assert detect_card_scheme("2300000000000000") == "mastercard"
        assert detect_card_scheme("2500000000000000") == "mastercard"
        assert detect_card_scheme("2720000000000000") == "mastercard"

    def test_amex_starts_with_34_or_37(self):
        """Test American Express detection (starts with 34 or 37)."""
        assert detect_card_scheme("340000000000000") == "amex"
        assert detect_card_scheme("370000000000000") == "amex"
        assert detect_card_scheme("378282246310005") == "amex"

    def test_discover_starts_with_6011(self):
        """Test Discover detection (starts with 6011)."""
        assert detect_card_scheme("6011000000000000") == "discover"
        assert detect_card_scheme("6011111111111117") == "discover"

    def test_discover_starts_with_65(self):
        """Test Discover detection (starts with 65)."""
        assert detect_card_scheme("6500000000000000") == "discover"
        assert detect_card_scheme("6599999999999999") == "discover"

    def test_discover_644_to_649(self):
        """Test Discover detection (starts with 644-649)."""
        assert detect_card_scheme("6440000000000000") == "discover"
        assert detect_card_scheme("6450000000000000") == "discover"
        assert detect_card_scheme("6490000000000000") == "discover"

    def test_discover_622126_to_622925(self):
        """Test Discover detection (starts with 622126-622925)."""
        assert detect_card_scheme("6221260000000000") == "discover"
        assert detect_card_scheme("6225000000000000") == "discover"
        assert detect_card_scheme("6229250000000000") == "discover"

    def test_unknown_card_scheme(self):
        """Test unknown card schemes."""
        assert detect_card_scheme("1234567890123456") == "unknown"
        assert detect_card_scheme("9999999999999999") == "unknown"
        assert detect_card_scheme("3000000000000000") == "unknown"  #not 34 or 37

    def test_empty_string(self):
        """Test with empty string."""
        assert detect_card_scheme("") == "unknown"

    def test_non_digit_string(self):
        """Test with non-digit characters."""
        assert detect_card_scheme("abcd-efgh-ijkl") == "unknown"

    def test_too_short_for_detection(self):
        """Test with very short numbers."""
        assert detect_card_scheme("4") == "visa"  # still detects via
        assert detect_card_scheme("3") == "unknown"  #  too short for amex
        assert detect_card_scheme("34") == "amex"  # just long enough!
