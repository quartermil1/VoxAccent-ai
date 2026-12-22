import os
import requests
from flask import Flask, jsonify, request, send_from_directory, Response

app = Flask(__name__, static_folder="static")
API_KEY = os.environ.get("ELEVENLABS_API_KEY", "").strip()
BASE = "https://api.elevenlabs.io/v1"

@app.get("/")
def home():
    return send_from_directory("static", "index.html")

def api_headers():
    return {"xi-api-key": API_KEY, "Content-Type": "application/json"}

@app.get("/api/voices")
def voices():
    if not API_KEY:
        return jsonify(error="Server is missing ELEVENLABS_API_KEY. Add it to your hosting environment variables."), 503
    try:
        r = requests.get(f"{BASE}/voices", headers=api_headers(), timeout=30)
        if not r.ok:
            return jsonify(error=f"Voice service returned {r.status_code}. Check your API key and account."), r.status_code
        data = r.json()
        return jsonify(voices=data.get("voices", []))
    except requests.RequestException:
        return jsonify(error="Could not reach the voice service. Check the server internet connection."), 502

@app.post("/api/speak")
def speak():
    if not API_KEY:
        return jsonify(error="Server is missing ELEVENLABS_API_KEY. Add it to your hosting environment variables."), 503
    data = request.get_json(silent=True) or {}
    text = str(data.get("text", "")).strip()
    voice_id = str(data.get("voice_id", "")).strip()
    emotion = data.get("emotion", "natural")
    delivery = data.get("delivery", "conversation")
    if not text:
        return jsonify(error="Please enter text."), 400
    if len(text) > 5000:
        return jsonify(error="Please keep each request to 5,000 characters or fewer."), 400
    if not voice_id or len(voice_id) > 100:
        return jsonify(error="Please select a valid voice."), 400

    # These settings influence delivery; the chosen voice and model still determine its character/accent.
    profiles = {
        "natural": (0.55, 0.0), "cheerful": (0.38, 0.25),
        "excited": (0.30, 0.45), "calm": (0.72, 0.0),
        "sad": (0.70, 0.0), "serious": (0.78, 0.0),
        "dramatic": (0.32, 0.40)
    }
    stability, style = profiles.get(emotion, profiles["natural"])
    if delivery == "story":
        stability = max(0.25, stability - 0.05)
    elif delivery == "announcement":
        stability = min(0.9, stability + 0.10)
    elif delivery == "presentation":
        stability = min(0.9, stability + 0.05)

    payload = {
        "text": text,
        "model_id": "eleven_v4",
        "output_format": "mp3_44100_128",
        "voice_settings": {
            "stability": stability,
            "similarity_boost": 0.75,
            "style": style,
            "use_speaker_boost": True
        }
    }
    try:
        r = requests.post(
            f"{BASE}/text-to-speech/{voice_id}?output_format=mp3_44100_128",
            headers=api_headers(), json=payload, timeout=120
        )
        if not r.ok:
            return jsonify(error=f"Voice service error {r.status_code}: {r.text[:400]}"), r.status_code
        return Response(r.content, mimetype="audio/mpeg", headers={"Cache-Control": "no-store"})
    except requests.Timeout:
        return jsonify(error="The voice service took too long. Try a shorter text."), 504
    except requests.RequestException:
        return jsonify(error="Could not connect to the voice service."), 502

if __name__ == "__main__":
    # Local testing only. For public deployment use a production WSGI server.
    app.run(host="127.0.0.1", port=5000, debug=False)
