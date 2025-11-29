import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

# Enable CORS for all local testing (file://, localhost)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

from app.api.health import router as health_router
app.include_router(health_router, prefix="/api")

@app.get("/")
async def root():
    return {"message": "Tathya AI backend running"}
