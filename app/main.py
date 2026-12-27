import os
import shutil
import uuid
from fastapi import FastAPI, File, HTTPException, UploadFile
from app.transcriber import transcribe_audio

app = FastAPI(
    title="Whisper Note API",
    description="Local audio transcription service with segment timestamps built using FastAPI and OpenAI Whisper.",
    version="0.2.0",
)

@app.get("/")
def health_check():
    return {"status": "running", "service": "Whisper Note API", "version": "0.2.0"}

@app.post("/transcribe")
async def create_transcription(file: UploadFile = File(...)):
    temp_filename = f"temp_{uuid.uuid4()}_{file.filename}"
    try:
        with open(temp_filename, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        transcription = transcribe_audio(temp_filename)
        return {
            "filename": file.filename,
            "detected_language": transcription["language"],
            "transcription": transcription["text"],
            "segments": transcription["segments"],
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        if os.path.exists(temp_filename):
            os.remove(temp_filename)