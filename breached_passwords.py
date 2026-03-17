import httpx
import hashlib

async def check_breached_password(password: str):
    sha1 = hashlib.sha1(password.encode()).hexdigest().upper()
    prefix = sha1[:5]
    url = f"https://api.pwnedpasswords.com/range/{prefix}"
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        if response.status_code != 200:
            return {"error": "API request failed"}
        hashes = response.text.splitlines()
        for line in hashes:
            hash_suffix, count = line.split(":")
            if sha1[5:] == hash_suffix:
                return {"breached": True, "count": int(count)}
    return {"breached": False}
