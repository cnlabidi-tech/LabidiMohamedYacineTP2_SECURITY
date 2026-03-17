import pyotp

def generate_totp():
    secret = pyotp.random_base32()
    totp = pyotp.TOTP(secret)
    return {"secret": secret, "token": totp.now()}

def verify_totp(token: str, secret: str):
    totp = pyotp.TOTP(secret)
    return totp.verify(token)

if __name__ == "__main__":
    import sys
    if len(sys.argv) == 3:
        token, secret = sys.argv[1], sys.argv[2]
        print(verify_totp(token, secret))
    else:
        print(generate_totp())
