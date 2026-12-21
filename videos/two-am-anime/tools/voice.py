"""One line of dialogue from Gemini TTS -> assets/abeg.wav (run from the project folder)."""
import json, base64, subprocess, urllib.request
body = {"contents": [{"parts": [{"text": "Say this as a tired Nigerian university student in Lagos, natural Nigerian accent, quiet, defeated, breathing out first: [sighs] God... abeg."}]}],
        "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Puck"}}}}}
req = urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-3.1-flash-tts-preview:generateContent",
    data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": "proxy"})
d = json.load(urllib.request.urlopen(req, timeout=200))
pcm = base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", "-", "-ar", "48000", "assets/abeg.wav"], input=pcm, check=True)
