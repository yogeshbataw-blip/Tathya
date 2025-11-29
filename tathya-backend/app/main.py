from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from google import genai

client = genai.Client(api_key="AIzaSyB7-FylX2jOGqQrvcR3Vhpywba-j0d_2V8")

app = FastAPI()

# Allow frontend (HTML) to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Query(BaseModel):
    text: str

@app.post("/api/verify")
async def verify_text(query: Query):
    """
    Receives text from frontend and sends it to Gemini for verification.
    """
    try:
        # Call Gemini (with Google Search enabled)
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=query.text,
            tools=[{"google_search": {}}]
        )

        # Return only clean text to frontend
        return {
            "result": response.text or "No response generated.",
        }

    except Exception as e:
        return {"error": str(e)}

