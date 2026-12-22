# VoxAccent AI V2 — starter backend

This version connects the browser app to ElevenLabs through a Python server.
The API key stays on the server and is never placed in the HTML/JavaScript.

## What you need
- An ElevenLabs account and API key.
- A computer or hosting service that can run Python 3.10+.
- Internet access on the server.

## Run locally
1. Extract this folder.
2. Open a terminal in this folder.
3. Install dependencies:
   `pip install -r requirements.txt`
4. Set your API key as an environment variable:
   - macOS/Linux: `export ELEVENLABS_API_KEY="your_key_here"`
   - Windows PowerShell: `$env:ELEVENLABS_API_KEY="your_key_here"`
5. Start the server:
   `python app.py`
6. Open `http://127.0.0.1:5000` in a browser on the same computer.

## Important for Android testing
The server must be running somewhere reachable by your phone. `127.0.0.1` on the phone refers to the phone itself, not your computer. For phone testing, deploy this app to a trusted HTTPS host and set `ELEVENLABS_API_KEY` in that host's secret/environment-variable settings.

## Security before public launch
- Never paste your API key into `static/index.html`, a mobile app, or a public repository.
- Use HTTPS.
- Add user accounts, per-user usage limits, request rate limits, and billing controls before opening the app to the public.
- Restrict the API key's permissions and usage quota in the ElevenLabs dashboard.
- This starter has a 5,000-character per-request limit but is not a complete production security system.

## Voice and accent notes
The voice's accent comes mainly from the selected voice. The app lists voices available to your ElevenLabs account. A Jamaican voice is not guaranteed to be available; choose a suitable Jamaican/Caribbean voice if one appears in your account's voice library. The expression presets adjust voice settings, but the result varies by voice/model.

## Model and cost
This starter requests `eleven_v4` and MP3 output. ElevenLabs charges usage according to the account plan/credits and current pricing. Test with short text first and check your account's usage dashboard.
