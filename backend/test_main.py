from fastapi.testclient import TestClient
from main import app
import os

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "HARK AI Lite API is running"}

def test_upload_audio():
    # Create a dummy file
    filename = "test_audio.wav"
    with open(filename, "wb") as f:
        f.write(b"dummy audio content")

    with open(filename, "rb") as f:
        response = client.post("/upload", files={"file": (filename, f, "audio/wav")})
    
    # Clean up
    os.remove(filename)

    assert response.status_code == 200
    data = response.json()
    assert "audio_name" in data
    assert "utterances" in data
    assert len(data["utterances"]) > 0
    assert data["audio_name"] == filename
