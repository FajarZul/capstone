from pydantic import BaseModel
from typing import Optional

class RegisterRequest(BaseModel):
    email: str
    password: str
    site_url: str

class LoginRequest(BaseModel):
    email: str
    password: str

class VerifyRequest(BaseModel):
    api_key: str
    site_url: str

class AddSiteRequest(BaseModel):
    user_id: str
    site_url: str