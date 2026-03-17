import requests

base_url = "http://localhost:8005"

# اختبار فحص قوة كلمة المرور
try:
    response = requests.get(f"{base_url}/password/strength?password=Password123!")
    print("Password Strength:", response.json())
except Exception as e:
    print("Error in password strength:", e)

# اختبار توليد كلمة مرور قوية
try:
    response = requests.get(f"{base_url}/password/generate")
    print("Generated Password:", response.json())
except Exception as e:
    print("Error in password generate:", e)

# اختبار توليد عبارة مرور
try:
    response = requests.get(f"{base_url}/passphrase/generate")
    print("Generated Passphrase:", response.json())
except Exception as e:
    print("Error in passphrase generate:", e)

# اختبار توليد 2FA
try:
    response = requests.get(f"{base_url}/2fa/generate")
    totp_data = response.json()
    print("TOTP Data:", totp_data)
except Exception as e:
    print("Error in 2FA generate:", e)

# اختبار التحقق من 2FA
try:
    response = requests.get(f"{base_url}/2fa/verify?token={totp_data['totp']['token']}&secret={totp_data['totp']['secret']}")
    print("TOTP Verification:", response.json())
except Exception as e:
    print("Error in 2FA verify:", e)

# اختبار فحص كلمة مرور مخترقة
try:
    response = requests.get(f"{base_url}/password/breached?password=password")
    print("Breached Password Check:", response.json())
except Exception as e:
    print("Error in breached password:", e)