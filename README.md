# SecureSpeak (Flask Backend) - Diya Panwar

Simple Flask backend stub for speech transcription service.

## Endpoints
- `GET /` — health check
- `POST /transcribe` — accepts audio (multipart file under key `audio`) or JSON with `audio_url`. Currently returns a mock transcription and confidence score.

## Run locally
```bash
# 1. create and activate venv
python3 -m venv venv
source venv/bin/activate   # macOS / Linux
# On Windows (cmd): venv\Scripts\activate
pip install -r requirements.txt

# 2. run
python app.py
# or with gunicorn
gunicorn app:app
```

## Test
Health check:
```bash
curl http://127.0.0.1:5000/
```

Transcribe (mock):
```bash
curl -X POST http://127.0.0.1:5000/transcribe \
  -H "Content-Type: application/json" \
  -d '{"audio_url":"https://example.com/audio.wav"}'
```

## Deploy
Recommended: Render or Railway. Use `gunicorn app:app` as the start command.

## Notes
- This repo is a stub for demo/deployment. Replace the `transcribe` logic with Whisper or an ASR provider for production.
- Add proper audio saving, security, and request validation in production.
