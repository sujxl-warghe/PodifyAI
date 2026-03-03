import webbrowser
import threading
import time
import base64
import requests

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from google.genai import Client
from elevenlabs import ElevenLabs


app = FastAPI()

# ---- CORS ----
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---- SERVE UI ----
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
def home():
    return FileResponse("static/index.html")


# ---- API BODY ----
class RequestBody(BaseModel):
    url: str
    firecrawl_key: str
    gemini_key: str
    elevenlabs_key: str


def scrape_blog(url, api_key):
    res = requests.post(
        "https://api.firecrawl.dev/v1/scrape",
        json={"url": url, "formats": ["markdown"]},
        headers={"Authorization": f"Bearer {api_key}"}
    )

    res.raise_for_status()
    data = res.json()

    if "markdown" in data:
        return data["markdown"]

    if "data" in data and "markdown" in data["data"]:
        return data["data"]["markdown"]

    raise Exception("Markdown not found")


def summarize_with_gemini(text, key):
    client = Client(api_key=key)

    res = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"""
Convert this blog into a conversational podcast script.
Friendly tone, intro + outro, paragraph only.
Max length 2000 characters.

{text}
"""
    )

    return res.text


@app.post("/generate")
def generate(req: RequestBody):

    markdown = scrape_blog(req.url, req.firecrawl_key)

    script = summarize_with_gemini(markdown, req.gemini_key)

    client = ElevenLabs(api_key=req.elevenlabs_key)

    audio_stream = client.text_to_speech.convert(
        text=script,
        voice_id="JBFqnCBsd6RMkjVDRZzb",
        model_id="eleven_multilingual_v2"
    )

    audio_bytes = b"".join(chunk for chunk in audio_stream if chunk)

    return {
        "script": script,
        "audio": base64.b64encode(audio_bytes).decode()
    }


# ---- AUTO OPEN BROWSER ----
def open_browser():
    time.sleep(1)
    webbrowser.open("http://127.0.0.1:8000")


threading.Thread(target=open_browser).start()
