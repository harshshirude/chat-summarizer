import os
from dotenv import load_dotenv
from fastapi import FastAPI

load_dotenv()
gemini_key = os.getenv("GEMINI_API_KEY")
youtube_key = os.getenv("YOUTUBE_API_KEY")

app = FastAPI()

@app.get("/")
def root():
    return {"status": "ok"}
