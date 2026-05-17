from fastapi import APIRouter, HTTPException
from api.models.schemas import AddSiteRequest
from api.config.database import supabase
from api.utils.security import generate_api_key
from api.utils.response import success_response

router = APIRouter()

@router.get("/sites/{user_id}")
async def get_user_sites(user_id: str):
    sites = supabase.table("sites").select("*").eq("user_id", user_id).execute()
    return success_response(data={"sites": sites.data})

@router.post("/add-site")
async def add_site(req: AddSiteRequest):
    api_key = generate_api_key()
    
    supabase.table("sites").insert({
        "user_id": req.user_id,
        "site_url": req.site_url,
        "api_key": api_key
    }).execute()
    
    return success_response(
        data={"api_key": api_key},
        message="Website baru berhasil ditambahkan"
    )

@router.delete("/sites/{site_id}")
async def delete_site(site_id: str):
    supabase.table("sites").delete().eq("id", site_id).execute()
    return success_response(message="Website berhasil dihapus") 