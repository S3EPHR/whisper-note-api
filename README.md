# Whisper Note API

A modular REST API for local audio transcription with segment-level timestamps, built with **FastAPI** and **OpenAI Whisper**.

## Demo
![Swagger UI Response](demo1_suc.tiff)

## Features
- **Local Inference:** Runs Whisper models locally and in a secre way with zero external API costs or data privacy leaks.
- **Automatic Language Detection:** Supports multilingual audio transcription (tested with English and German).
- **Timestamped Segments:** Returns structured start/end timestamps alongside full text transcripts.
- **Interactive Documentation:** Auto-generated Swagger UI out of the box.

## Tech Stack
- **Backend:** Python 3.12, FastAPI, Uvicorn
- **ML / Audio:** OpenAI Whisper, PyTorch, FFmpeg

## Quickstart

```bash
git clone [https://github.com/S3EPHR/whisper-note-api{ (https://github.com/S3EPHR/whisper-note-api)
cd whisper-note-api
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload