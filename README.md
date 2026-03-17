# Practical Work Assignment: Password Security Module

## Project Overview
This project implements a password security module as a microservice, exposing RESTful API endpoints for:
- Password Strength Verification
- Secure Password Generation
- Passphrase Generation
- Two-Factor Authentication (TOTP)
- Breached Passwords Analysis (Have I Been Pwned integration)

## Project Structure
- `main.py`: Entry point for the API server
- `password_strength.py`: Password strength verification logic
- `secure_password.py`: Secure password generation logic
- `passphrase.py`: Passphrase generation logic
- `totp.py`: TOTP two-factor authentication logic
- `breached_passwords.py`: Breached password analysis logic
- `requirements.txt`: Python dependencies
- `tests/`: Test cases for each feature
- `docs/`: Documentation (API endpoints, libraries, test cases)

## Setup Instructions
1. Install dependencies: `pip install -r requirements.txt`
2. Run the API server: `python main.py`
3. Test endpoints using provided test cases or tools like Postman.

## Documentation
- Libraries used
- API endpoints (request/response formats)
- Test cases for reliability

---

Best of luck to everyone.