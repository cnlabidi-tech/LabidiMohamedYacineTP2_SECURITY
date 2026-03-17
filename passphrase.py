import secrets

wordlist = [
    "apple", "banana", "cherry", "date", "elderberry", "fig", "grape", "honeydew"
]

def generate_passphrase(num_words: int = 4):
    return ' '.join(secrets.choice(wordlist) for _ in range(num_words))
