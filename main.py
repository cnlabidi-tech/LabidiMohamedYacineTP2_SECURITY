from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from password_strength import verify_password_strength
from secure_password import generate_secure_password
from passphrase import generate_passphrase
from totp import generate_totp, verify_totp
from breached_passwords import check_breached_password
import uvicorn


app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/password/strength")
def password_strength(password: str):
    return verify_password_strength(password)

@app.get("/password/generate")
def password_generate():
    return {"password": generate_secure_password()}

@app.get("/passphrase/generate")
def passphrase_generate():
    return {"passphrase": generate_passphrase()}

@app.get("/2fa/generate")
def twofa_generate():
    return {"totp": generate_totp()}

@app.get("/2fa/verify")
def twofa_verify(token: str, secret: str):
    return {"valid": verify_totp(token, secret)}

@app.get("/password/breached")
async def password_breached(password: str):
    return await check_breached_password(password)


from fastapi.responses import FileResponse

@app.get("/")
def root():
    return FileResponse("static/index.html")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8005)
