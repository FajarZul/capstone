from pydantic import BaseModel
from typing import Optional, List, Any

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

# Schema untuk satu log
class LogItem(BaseModel):
    type: str
    data: dict
    timestamp: str
    ip_address: str

# Schema untuk batch log dari plugin
class LogBatchRequest(BaseModel):
    site_token: str
    logs: List[LogItem]

# Schema untuk heartbeat
class HeartbeatRequest(BaseModel):
    site_token: str
    site_url: str
    wordpress_version: str
    plugin_version: str
    timestamp: str