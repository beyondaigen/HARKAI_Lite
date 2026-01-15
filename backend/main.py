from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import time
import json
from transcription_service import process_audio

app = FastAPI(title="HARK AI Lite Backend")

# CORS setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For development; and restrict in production and test
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    print("HARK AI Lite API is running")
    return {"message": "HARK AI Lite API is running"}

@app.post("/upload")
async def upload_audio(file: UploadFile = File(...)):
    # Simulate processing
    result = await process_audio(file)
    return result

@app.get("/health")
def health_check():
    return {"status": "healthy"}
