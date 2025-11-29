from fastapi import APIRouter, Request
from pydantic import BaseModel
from fastapi.responses import JSONResponse
import os

router = APIRouter()

class VerifyRequest(BaseModel):
    text: str

@router.post("/verify")
async def verify_text(payload: VerifyRequest):
    if os.getenv("MOCK_MODE", "true") == "true":
        return JSONResponse(content={
            "summary": "This is a mock verification summary.",
            "sources": [
                {"title": "Example Source", "url": "https://example.com"}
            ],
            "confidence": 0.82
        })
    else:
        # Real Gemini integration goes here later
        return JSONResponse(content={"error": "Real mode not yet implemented"}, status_code=501)
