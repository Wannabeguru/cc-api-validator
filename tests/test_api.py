"""
Integration tests for the FastAPI endpoints.
"""
import pytest
from fastapi.testclient import TestClient

from src.main import app

client = TestClient(app)


class TestHealthEndpoint:
    """Test cases for the /health endpoint."""

    def test_health_check_returns_ok(self):
        """Test that health check returns status ok."""
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json() == {"status": "ok"}


class TestValidateEndpoint:
    """Test cases for the /validate endpoint."""

    def test_valid_visa_card(self):
        """Test with a valid Visa card number."""
        response = client.post("/validate", json={"number": "4111111111111111"})
        assert response.status_code == 200
        data = response.json()
        assert data["valid"] is True
        assert data["scheme"] == "visa"
        assert data["message"] == "OK"

    def test_valid_mastercard(self):
        """Test with a valid Mastercard number."""
        response = client.post("/validate", json={"number": "5500000000000004"})
        assert response.status_code == 200
        data = response.json()
        assert data["valid"] is True
        assert data["scheme"] == "mastercard"
        assert data["message"] == "OK"

    def test_valid_amex(self):
        """Test with a valid American Express number."""
        response = client.post("/validate", json={"number": "378282246310005"})
        assert response.status_code == 200
        data = response.json()
        assert data["valid"] is True
        assert data["scheme"] == "amex"
        assert data["message"] == "OK"

    def test_valid_discover(self):
        """Test with a valid Discover card number."""
        response = client.post("/validate", json={"number": "6011111111111117"})
        assert response.status_code == 200
        data = response.json()
        assert data["valid"] is True
        assert data["scheme"] == "discover"
        assert data["message"] == "OK"

    def test_valid_card_with_spaces(self):
        """Test that spaces are properly stripped."""
        response = client.post("/validate", json={"number": "4111 1111 1111 1111"})
        assert response.status_code == 200
        data = response.json()
        assert data["valid"] is True
        assert data["scheme"] == "visa"

    def test_valid_card_with_dashes(self):
        """Test that dashes are properly stripped."""
        response = client.post("/validate", json={"number": "4111-1111-1111-1111"})
        assert response.status_code == 200
        data = response.json()
        assert data["valid"] is True
        assert data["scheme"] == "visa"

    def test_valid_card_with_mixed_separators(self):
        """Test with both spaces and dashes."""
        response = client.post("/validate", json={"number": "4539 1488-0343 6467"})
        assert response.status_code == 200
        data = response.json()
        assert data["valid"] is True
        assert data["scheme"] == "visa"

    def test_invalid_card_wrong_checksum(self):
        """Test with invalid card number (wrong Luhn checksum)."""
        response = client.post("/validate", json={"number": "4111111111111112"})
        assert response.status_code == 200
        data = response.json()
        assert data["valid"] is False

    def test_invalid_card_too_short(self):
        """Test with card number too short (less than 12 digits)."""
        response = client.post("/validate", json={"number": "12345678901"})
        assert response.status_code == 400
        data = response.json()
        assert "error" in data
        assert "12 and 19 digits" in data["error"]

    def test_invalid_card_too_long(self):
        """Test with card number too long (more than 19 digits)."""
        response = client.post("/validate", json={"number": "12345678901234567890"})
        assert response.status_code == 400
        data = response.json()
        assert "error" in data
        assert "12 and 19 digits" in data["error"]

    def test_invalid_empty_string(self):
        """Test with empty card number."""
        response = client.post("/validate", json={"number": ""})
        # Accept either 400 or 422 (Pydantic validation error)
        assert response.status_code in [400, 422]
        data = response.json()
        assert "error" in data or "detail" in data

    def test_invalid_whitespace_only(self):
        """Test with whitespace-only card number."""
        response = client.post("/validate", json={"number": "   "})
        # Accept either 400 or 422 (Pydantic validation error)
        assert response.status_code in [400, 422]
        data = response.json()
        assert "error" in data or "detail" in data

    def test_invalid_non_numeric_characters(self):
        """Test with letters in card number."""
        response = client.post("/validate", json={"number": "4111abcd1111efgh"})
        assert response.status_code == 400
        data = response.json()
        assert "error" in data
        assert "digits" in data["error"].lower()

    def test_invalid_special_characters(self):
        """Test with special characters (other than spaces/dashes)."""
        response = client.post("/validate", json={"number": "4111*1111#1111@1111"})
        assert response.status_code == 400
        data = response.json()
        assert "error" in data

    def test_missing_number_field(self):
        """Test with missing 'number' field in request."""
        response = client.post("/validate", json={})
        assert response.status_code == 422  #this is a fastapi validation error

    def test_null_number_field(self):
        """Test with null 'number' field."""
        response = client.post("/validate", json={"number": None})
        assert response.status_code == 422  #this is a fastapi validation error

    def test_invalid_json(self):
        """Test with malformed JSON."""
        response = client.post(
            "/validate",
            data="this is not json",
            headers={"Content-Type": "application/json"},
        )
        assert response.status_code == 422

    def test_example_from_spec(self):
        """Test the exact example from the specification."""
        response = client.post("/validate", json={"number": "4111111111111111"})
        assert response.status_code == 200
        data = response.json()
        assert data["valid"] is True
        assert data["scheme"] == "visa"
        assert data["message"] == "OK"

    def test_valid_card_scheme_unknown(self):
        """Test with a valid card number but unknown scheme."""
        #here we create a number that passes luhn but doesnt match known schemas
        response = client.post("/validate", json={"number": "9999999999999995"})
        assert response.status_code == 200
        data = response.json()
        assert data["valid"] is True
        assert data["scheme"] == "unknown"
