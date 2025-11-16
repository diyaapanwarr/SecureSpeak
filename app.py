from flask import Flask, request, jsonify
import uuid
import os

app = Flask(__name__)

@app.route("/", methods=["GET"])
def index():
    return jsonify({"status": "SecureSpeak backend running"})

@app.route("/transcribe", methods=["POST"])
def transcribe():
    """
    Expects either:
     - multipart/form-data file under key 'audio'
     - or JSON with 'audio_url' (publicly accessible URL)
    This is a stub that returns a mock transcription & confidence.
    Replace this with a real ASR call (Whisper, OpenAI, etc.) later.
    """
    transcription = "This is a sample transcription from SecureSpeak."
    response = {
        "id": str(uuid.uuid4()),
        "transcription": transcription,
        "confidence": 0.95,
        "note": "This is a mock response (stub). Replace with real ASR integration."
    }
    return jsonify(response), 200

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
