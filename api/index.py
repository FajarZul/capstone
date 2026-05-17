from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes import auth, verify, sites, logs

app = FastAPI(title="WP Monitoring API", version="1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router,   prefix="/api", tags=["Authentication"])
app.include_router(verify.router, prefix="/api", tags=["Verification"])
app.include_router(sites.router,  prefix="/api", tags=["Sites"])
app.include_router(logs.router,   prefix="/api", tags=["Logs"])

@app.get("/api")
def home():
    return {"message": "WP Monitoring API is running", "version": "1.0"}

@app.get("/api/health")
def health():
    return {"status": "healthy"}