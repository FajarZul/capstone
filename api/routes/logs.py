from fastapi import APIRouter, HTTPException
from api.models.schemas import LogBatchRequest, HeartbeatRequest
from api.config.database import supabase
from api.utils.response import success_response
from api.config.mongodb import logs_collection
from datetime import datetime

router = APIRouter()

@router.post("/logs")
async def receive_logs(req: LogBatchRequest):

    # Validasi site_token
    site = supabase.table("sites").select("*, users(email)").eq("site_token", req.site_token).execute()

    if not site.data:
        raise HTTPException(401, "Site token tidak valid")

    site_data = site.data[0]
    site_id   = site_data["id"]
    user_id   = site_data["user_id"]

    # Siapkan dokumen untuk MongoDB
    documents = []
    for log in req.logs:
        documents.append({
            "site_id"    : site_id,
            "user_id"    : user_id,
            "site_url"   : site_data["site_url"],
            "type"       : log.type,
            "data"       : log.data,
            "ip_address" : log.ip_address,
            "timestamp"  : log.timestamp,
            "received_at": datetime.utcnow().isoformat()
        })

    # Insert batch ke MongoDB
    if documents:
        logs_collection.insert_many(documents)

    return success_response(
        data={"inserted": len(documents)},
        message=f"{len(documents)} log berhasil disimpan"
    )

@router.post("/heartbeat")
async def heartbeat(req: HeartbeatRequest):

    # Validasi site_token
    site = supabase.table("sites").select("*").eq("site_token", req.site_token).execute()

    if not site.data:
        raise HTTPException(401, "Site token tidak valid")

    # Update last_seen di Supabase
    supabase.table("sites").update({
        "last_seen"         : req.timestamp,
        "wordpress_version" : req.wordpress_version,
        "plugin_version"    : req.plugin_version
    }).eq("site_token", req.site_token).execute()

    return success_response(message="Heartbeat diterima")