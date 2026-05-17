from fastapi import APIRouter, HTTPException
from api.models.schemas import VerifyRequest
from api.config.database import supabase
from api.utils.security import generate_site_token
from api.utils.response import success_response

router = APIRouter()

@router.post("/verify-key")
async def verify_key(req: VerifyRequest):
    # Cek API Key
    result = supabase.table("sites").select("*, users(email)").eq("api_key", req.api_key).execute()
    
    if not result.data:
        raise HTTPException(401, "API Key tidak valid")
    
    site_data = result.data[0]
    
    # Verifikasi URL
    if site_data["site_url"] != req.site_url:
        raise HTTPException(401, "Site URL tidak cocok")
    
    # Generate site_token
    site_token = generate_site_token(
        site_id=str(site_data["id"]),
        user_email=site_data["users"]["email"]
    )
    
    # Update site_token di database
    supabase.table("sites").update({"site_token": site_token}).eq("id", site_data["id"]).execute()
    
    return success_response(
        data={"site_token": site_token},
        message="Verifikasi berhasil! Plugin siap digunakan."
    )