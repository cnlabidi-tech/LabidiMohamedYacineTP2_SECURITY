# Password Security Module - Final Report

**Student Name:** Labidi Mohamed Yacine  
**Subject:** Applied Programming Tasks: Exploring Password Security Essentials  
**Supervisor:** Dr. Brahim Ferik  
**Duration:** 7 Days

---

## 1. Introduction
The objective of this project is to design and implement a comprehensive, independent software module dedicated to password protection and management within the authentication lifecycle. The module is built as a microservice, exposing RESTful API endpoints and a simple web interface for password security tasks.

---

## 2. Technical Features
### 2.1 Password Strength Verifier
- **Description:** Evaluates password complexity based on entropy, length, and character diversity.
- **API Endpoint:** `/password/strength?password=...`
- **Sample Output:**
  ```json
  {"length":12,"entropy":48,"score":4,"strong":true}
  ```
- **Screenshot:**
  ![Password Strength](screenshots/password_strength.png)

### 2.2 Secure Password Generator
- **Description:** Generates cryptographically secure random passwords.
- **API Endpoint:** `/password/generate`
- **Sample Output:**
  ```json
  {"password": "%A:=T.LOxxddm`u:"}
  ```
- **Screenshot:**
  ![Password Generator](screenshots/password_generate.png)

### 2.3 Passphrase Generator
- **Description:** Generates high-entropy, human-memorable passphrases.
- **API Endpoint:** `/passphrase/generate`
- **Sample Output:**
  ```json
  {"passphrase": "banana fig date date"}
  ```
- **Screenshot:**
  ![Passphrase Generator](screenshots/passphrase_generate.png)

### 2.4 Two-Factor Authentication (2FA)
- **Description:** Implements TOTP (Time-based One-Time Password) protocol.
- **API Endpoints:**
  - `/2fa/generate`
  - `/2fa/verify?token=...&secret=...`
- **Sample Output:**
  ```json
  {"totp": {"secret": "OTSAKIFMSJ2CAQ7IH7ALSJPMAJEM4ER3", "token": "898797"}}
  {"valid": false}
  ```
- **Screenshot:**
  ![TOTP Generator](screenshots/totp_generate.png)
  ![TOTP Verify](screenshots/totp_verify.png)

### 2.5 Breached Passwords Analysis
- **Description:** Checks passwords against the Have I Been Pwned API to detect compromised credentials.
- **API Endpoint:** `/password/breached?password=...`
- **Sample Output:**
  ```json
  {"breached": true, "count": 52256179}
  ```
- **Screenshot:**
  ![Breached Password](screenshots/breached_password.png)

---

## 3. Engineering Details
- **Programming Language:** Python
- **Frameworks/Libraries:** FastAPI, PyOTP, httpx, Uvicorn, Passlib, Python-dotenv
- **API Framework:** RESTful endpoints
- **Web Interface:** Simple HTML/JS frontend for user interaction

---

## 4. Testing
- **Automated Test Script:** `python tests/test_api.py`
- **Sample Output:**
  ```
  Password Strength: {'length': 12, 'entropy': 48, 'score': 4, 'strong': True}
  Generated Password: {'password': '%A:=T.LOxxddm`u:'}
  Generated Passphrase: {'passphrase': 'banana fig date date'}
  TOTP Data: {'totp': {'secret': 'OTSAKIFMSJ2CAQ7IH7ALSJPMAJEM4ER3', 'token': '898797'}}
  TOTP Verification: {'valid': False}
  Breached Password Check: {'breached': True, 'count': 52256179}
  ```
- **Screenshot:**
  ![Test Script Output](screenshots/test_script.png)

---

## 5. Screenshots
- ![Server Running](screenshots/server_running.png)
- ![Web Interface](screenshots/web_interface.png)
- ![Password Strength](screenshots/password_strength.png)
- ![Password Generator](screenshots/password_generate.png)
- ![Passphrase Generator](screenshots/passphrase_generate.png)
- ![Breached Password](screenshots/breached_password.png)
- ![Test Script Output](screenshots/test_script.png)

---

## 6. How to Run
1. Install requirements: `pip install -r requirements.txt`
2. Activate the virtual environment: `& "c:\Users\MOHAMED YACINE\Desktop\TP2_SECURITY\.venv\Scripts\Activate.ps1"`
3. Run the server: `python main.py`
4. Open [http://localhost:8005/](http://localhost:8005/) in your browser.
5. Use the web interface or API endpoints as documented above.

---

## 7. Notes
- The project is fully documented in `docs/documentation.md`.
- All features are tested and screenshots are provided.
- For any questions, please contact: Labidi Mohamed Yacine

---

**Best of luck to everyone!**
