from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
import os
app = FastAPI(title="КУРАЖ GOLD")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.get("/")
def home():
    return FileResponse("index.html")
@app.get("/health")
def health():
    return {"status": "ok", "app": "КУРАЖ GOLD"}
@app.get("/api/me")
def me():
    return {
        "user_id": 0,
        "balance": 10000,
        "inv": []
    }
