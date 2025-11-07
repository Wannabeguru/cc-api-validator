"""
credit card Validator API

this API provides endpoints to validate credit card numbers using the Luhn algorithm
and detect card schemes (visa, mastercard, amex, discover).
"""
from fastapi import FastAPI, HTTPException, status
from fastapi.responses import JSONResponse

from src.card_schemes import detect_card_scheme
from src.logger import log_validation_request
from src.luhn import clean_card_number, is_valid_length, validate_luhn
from src.models import (
    CardValidationRequest,
    CardValidationResponse,
    ErrorResponse,
    HealthResponse,
)

app = FastAPI(
    title="Credit Card Validator API",
    description="Validate credit card numbers using the Luhn algorithm",
    version="1.0.0",
)


@app.get("/health", response_model=HealthResponse, tags=["Health"])
async def health_check() -> HealthResponse:
    """
    Health check endpoint.

    Returns:
        HealthResponse with status "ok"
    """
    return HealthResponse(status="ok")


@app.post(
    "/validate",
    response_model=CardValidationResponse,
    responses={
        400: {"model": ErrorResponse, "description": "Bad Request - Invalid input"}
    },
    tags=["Validation"],
)
async def validate_card(request: CardValidationRequest) -> CardValidationResponse:
    """
    Validate a credit card number using the Luhn algorithm.

    The endpoint:
    - strips spaces and dashes from the input
    - validates the length is between 12-19 digits
    - oerforms Luhn algorithm validation
    - Detects the card scheme (Visa, Mastercard, Amex, Discover)
    - Logs requests with masked card numbers (only last 4 digits visible)

    Args:
        request: CardValidationRequest containing the card number

    Returns:
        CardValidationResponse with validation result, card scheme, and message

    Raises:
        HTTPException: 400 error for invalid input
    """
    try:
        # Clean the card number (remove spaces and dashes)
        cleaned_number = clean_card_number(request.number)

        # Validate that the cleaned number contains only digits
        if not cleaned_number.isdigit():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Card number must contain only digits, spaces, or dashes",
            )

        # Validate length (12-19 digits)
        if not is_valid_length(cleaned_number):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Card number must be between 12 and 19 digits",
            )

        # Perform Luhn validation
        is_valid = validate_luhn(cleaned_number)

        # Detect card scheme
        scheme = detect_card_scheme(cleaned_number)

        # Log the request with masked card number
        log_validation_request(cleaned_number, is_valid, scheme)

        return CardValidationResponse(
            valid=is_valid,
            scheme=scheme,
            message="OK",
        )

    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except ValueError as e:
        # Handle Pydantic validation errors
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )
    except Exception as e:
        # Catch any unexpected errors
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid input: {str(e)}",
        )


# Custom exception handler for HTTPException to return consistent error format
@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc: HTTPException):
    """Handle HTTP exceptions and return consistent error format."""
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": exc.detail},
    )
