import hashlib
import secrets
import jwt
import time
import os

JWT_SECRET = os.getenv("JWT_SECRET", "default-secret")

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

def generate_api_key() -> str:
    return secrets.token_urlsafe(32)

def generate_site_token(site_id: str, user_email: str) -> str:
    return jwt.encode({
        "site_id": site_id,
        "user_email": user_email,
        "exp": int(time.time()) + 30 * 24 * 3600
    }, JWT_SECRET, algorithm="HS256")

def verify_site_token(token: str) -> dict:
    try:
        return jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
    except:
        return None