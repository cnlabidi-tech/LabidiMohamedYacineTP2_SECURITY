import re

def verify_password_strength(password: str):
    length = len(password)
    has_upper = bool(re.search(r'[A-Z]', password))
    has_lower = bool(re.search(r'[a-z]', password))
    has_digit = bool(re.search(r'\d', password))
    has_special = bool(re.search(r'[^A-Za-z0-9]', password))
    entropy = length * (has_upper + has_lower + has_digit + has_special)
    score = sum([has_upper, has_lower, has_digit, has_special])
    return {
        "length": length,
        "entropy": entropy,
        "score": score,
        "strong": length >= 8 and score >= 3
    }
