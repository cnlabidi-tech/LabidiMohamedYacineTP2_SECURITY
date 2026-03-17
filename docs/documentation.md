# Password Security Module Documentation

## Libraries Used
- **FastAPI**: Web framework for building APIs.
- **PyOTP**: Library for generating and verifying TOTP tokens.
- **Requests**: HTTP library for API calls (used in breached password check).
- **Passlib**: Password hashing library (not used in this version, but included for future extensions).
- **Python-dotenv**: Environment variable management (not used yet, but included).
- **Uvicorn**: ASGI server for running FastAPI.

## API Endpoints

### 1. Password Strength Verification
- **Endpoint**: `GET /password/strength`
- **Parameters**: `password` (string)
- **Response**:
  ```json
  {
    "length": 12,
    "entropy": 48,
    "score": 4,
    "strong": true
  }
  ```

### 2. Secure Password Generation
- **Endpoint**: `GET /password/generate`
- **Response**:
  ```json
  {
    "password": "A1b2C3d4E5f6G7h8!"
  }
  ```

### 3. Passphrase Generation
- **Endpoint**: `GET /passphrase/generate`
- **Response**:
  ```json
  {
    "passphrase": "apple banana cherry date"
  }
  ```

### 4. TOTP Generation
- **Endpoint**: `GET /2fa/generate`
- **Response**:
  ```json
  {
    "secret": "JBSWY3DPEHPK3PXP",
    "token": "123456"
  }
  ```

### 5. TOTP Verification
- **Endpoint**: `GET /2fa/verify`
- **Parameters**: `token` (string), `secret` (string)
- **Response**:
  ```json
  {
    "valid": true
  }
  ```

### 6. Breached Password Check
- **Endpoint**: `GET /password/breached`
- **Parameters**: `password` (string)
- **Response**:
  ```json
  {
    "breached": true,
    "count": 12345
  }
  ```

## Test Cases
Run the test script: `python tests/test_api.py`
This will test all endpoints and print the results.

## Running the Project
1. Activate the virtual environment: `& "c:\Users\MOHAMED YACINE\Desktop\TP2_SECURITY\.venv\Scripts\Activate.ps1"`
2. Run the server: `python main.py`
3. Access the API at `http://localhost:8000`

## Notes
- The breached password check uses the Have I Been Pwned API (k-anonymity).
- TOTP uses time-based one-time passwords.
- Password strength is calculated based on length and character variety.