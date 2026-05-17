from fastapi import APIRouter, HTTPException
from api.models.schemas import RegisterRequest, LoginRequest
from api.config.database import supabase
from api.utils.security import hash_password, generate_api_key
from api.utils.response import success_response

router = APIRouter()

@router.post("/register")
async def register(req: RegisterRequest):
    # Cek email sudah terdaftar
    existing = supabase.table("users").select("*").eq("email", req.email).execute()
    if existing.data:
        raise HTTPException(400, "Email sudah terdaftar")
    
    # Insert user
    user = supabase.table("users").insert({
        "email": req.email,
        "password_hash": hash_password(req.password)
    }).execute()
    
    # Generate API Key untuk site pertama
    api_key = generate_api_key()
    
    # Insert site
    supabase.table("sites").insert({
        "user_id": user.data[0]["id"],
        "site_url": req.site_url,
        "api_key": api_key
    }).execute()
    
    return success_response(
        data={"api_key": api_key},
        message="Registrasi berhasil! Silakan copy API Key ke plugin WordPress"
    )