# Credit Card Validator API

A REST API that validates credit card numbers using the Luhn algorithm and detects card schemes (Visa, Mastercard, American Express, Discover).

a REST API that validates credit card numbers w/ the luhn algorithim. It also detects card schemes (visa, mastercard, amex, and discover)

## Features

- implementation of the luhn checksum algorithim
- detecting visa, mastercard, amex, and discover cards
- when logging we mask all but the last 4 digits of a card number in logs
- sanitze inputs by automatically stripping spaces and dashes from cards
- built w/ fast-api + auto-generated openapi docs
- deploy via docker docker containers


## API Endpoints

### POST `/validate`

Validates a credit card number and returns the card scheme.

validates credit card number & returns card scheme

**Request:**
```json
{
  "number": "4111111111111111"
}
```

**Response (200 OK):**
```json
{
  "valid": true,
  "scheme": "visa",
  "message": "OK"
}
```

**Error Response (400 Bad Request):**
```json
{
  "error": "Card number must be between 12 and 19 digits"
}
```

**Supported Card Schemes:**
- `visa`: Cards starting with 4
- `mastercard`: Cards starting with 51-55 or 2221-2720
- `amex`: Cards starting with 34 or 37
- `discover`: Cards starting with 6011, 65, 644-649, or 622126-622925
- `unknown`: Valid cards that don't match known schemes

### GET `/health`

Health check endpoint.

**Response (200 OK):**
```json
{
  "status": "ok"
}
```

## Requirements

- Python 3.11 or higher
- pip (Python package manager)

## Local Development Setup

### 1. Clone or Extract the Project

```bash
cd /path/to/credit-card-validator-api
```

### 2. Create a Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements-dev.txt
```

### 4. Run the Application

```bash
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

### 5. View API Documentation

FastAPI automatically generates interactive API documentation:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI Schema**: http://localhost:8000/openapi.json

## Running Tests

### Run All Tests

```bash
pytest
```

### Run with Coverage Report

```bash
pytest --cov=src --cov-report=term-missing
```

### Run Specific Test File

```bash
pytest tests/test_luhn.py
pytest tests/test_api.py
```

### View HTML Coverage Report

```bash
pytest --cov=src --cov-report=html
open htmlcov/index.html  
```

## Testing the API

### Using curl

```bash
# Valid Visa card
curl -X POST http://localhost:8000/validate \
  -H "Content-Type: application/json" \
  -d '{"number": "4111111111111111"}'

# Card with spaces
curl -X POST http://localhost:8000/validate \
  -H "Content-Type: application/json" \
  -d '{"number": "4111 1111 1111 1111"}'

# Invalid card
curl -X POST http://localhost:8000/validate \
  -H "Content-Type: application/json" \
  -d '{"number": "4111111111111112"}'

# Health check
curl http://localhost:8000/health
```

### Using Python requests

```python
import requests

response = requests.post(
    "http://localhost:8000/validate",
    json={"number": "4111111111111111"}
)
print(response.json())
```

## AWS EC2 Deployment

### Option 1: Docker Deployment (Recommended)

#### Prerequisites
- AWS EC2 instance (t2.micro or higher)
- Ubuntu 22.04 LTS or Amazon Linux 2023
- SSH access to the instance
- Security group allowing inbound traffic on port 8000

#### Step 1: Connect to EC2 Instance

```bash
ssh -i your-key.pem ubuntu@your-ec2-public-ip
```

#### Step 2: Install Docker

**For Ubuntu:**
```bash
sudo apt-get update
sudo apt-get install -y docker.io
sudo systemctl start docker
sudo systemctl enable docker
sudo usermod -aG docker ubuntu
```

**For Amazon Linux 2023:**
```bash
sudo yum update -y
sudo yum install -y docker
sudo systemctl start docker
sudo systemctl enable docker
sudo usermod -aG docker ec2-user
```

**Log out and log back in** for group changes to take effect.

#### Step 3: Copy Project Files to EC2

From your local machine:
```bash
scp -i your-key.pem -r /path/to/project ubuntu@your-ec2-public-ip:~/credit-card-validator
```

Or clone from git if you have it in a repository:
```bash
git clone <your-repo-url>
cd credit-card-validator
```

#### Step 4: Build and Run Docker Container

```bash
cd ~/credit-card-validator

# Build the Docker image
docker build -t credit-card-validator .

# Run the container
docker run -d \
  --name credit-card-api \
  -p 8000:8000 \
  --restart unless-stopped \
  credit-card-validator

# Check if it's running
docker ps

# View logs
docker logs credit-card-api

# Follow logs in real-time
docker logs -f credit-card-api
```

#### Step 5: Configure Security Group

In AWS Console:
1. Go to EC2 → Security Groups
2. Select your instance's security group
3. Add inbound rule:
   - Type: Custom TCP
   - Port: 8000
   - Source: 0.0.0.0/0 (or restrict to specific IPs)

#### Step 6: Test the Deployment

```bash
curl http://your-ec2-public-ip:8000/health
curl -X POST http://your-ec2-public-ip:8000/validate \
  -H "Content-Type: application/json" \
  -d '{"number": "4111111111111111"}'
```


#### Docker Management Commands

```bash
# Stop the container
docker stop credit-card-api

# Start the container
docker start credit-card-api

# Restart the container
docker restart credit-card-api

# View logs
docker logs credit-card-api

# Remove container
docker rm -f credit-card-api

# Update after code changes
docker build -t credit-card-validator .
docker stop credit-card-api
docker rm credit-card-api
docker run -d --name credit-card-api -p 8000:8000 --restart unless-stopped credit-card-validator
```


## Security Features

- no PAN logging card numbers are masked in logs (only last 4 digits)
- uses input validation with pydantic models
- container runs as non root user
-  health checks built in

## Test Cards

Use these test card numbers for validation:

 Card Scheme   Number             Valid 
 Visa         4111111111111111   yes   
 Visa         4111111111111112    no    
 Mastercard   5500000000000004    yes     
 Amex         378282246310005     yes    
 Discover     6011111111111117    yes   
