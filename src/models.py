"""
Pydantic models for request and response validation.
"""
from pydantic import BaseModel, Field, field_validator


class CardValidationRequest(BaseModel):
    """Request model for card validation endpoint."""

    number: str = Field(..., description="Credit card number to validate")

    @field_validator("number")
    @classmethod
    def validate_number_not_empty(cls, v: str) -> str:
        """Ensure the card number is not empty."""
        if not v or not v.strip():
            raise ValueError("Card number cannot be empty")
        return v


class CardValidationResponse(BaseModel):
    """Response model for successful card validation."""

    valid: bool = Field(..., description="Whether the card number is valid")
    scheme: str = Field(..., description="The detected card scheme (visa, mastercard, amex, discover, unknown)")
    message: str = Field(default="OK", description="Response message")


class ErrorResponse(BaseModel):
    """Response model for error cases."""

    error: str = Field(..., description="Error message describing what went wrong")


class HealthResponse(BaseModel):
    """Response model for health check endpoint."""

    status: str = Field(default="ok", description="Health status of the service")
