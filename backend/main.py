from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime

app = FastAPI(
    title="Omniscient API",
    version="0.0.1",
    description="Marketing Intelligence Platform - Day 1"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/")
def root():
    return {
        "message": "🚀 Omniscient API is running!",
        "status": "online",
        "version": "0.0.1",
        "timestamp": datetime.now().isoformat(),
        "day": 1,
        "builder": "You!"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "api": "omniscient",
        "ready": True
    }