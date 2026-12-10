"""Have a Gemini model listen to a voice take and report what it actually hears.

usage: python3 listen.py <file.wav> [expected script text]
"""
import base64, json, sys, urllib.request, urllib.error

path = sys.argv[1]
expected = sys.argv[2] if len(sys.argv) > 2 else ""
audio = base64.b64encode(open(path, "rb").read()).decode()
ask = (
    "You are a strict voice director reviewing a voiceover take for a product launch video. "
    "Listen carefully and answer in JSON with keys: "
    "transcript (list of {start_s, end_s, speaker, words} - write exactly what is spoken, including any stray words such as stage directions read aloud), "
    "accent (per speaker, be specific), emotion (per line: what it actually sounds like), "
    "naturalness (1-10, with the main thing that sounds synthetic), "
    "problems (list: mispronunciations, glitches, clipped words, odd pauses, wrong emotion, words not in the script), "
    "verdict (one sentence)."
)
if expected:
    ask += "\nThe intended script was:\n" + expected
body = {"contents": [{"role": "user", "parts": [
    {"inlineData": {"mimeType": "audio/wav", "data": audio}}, {"text": ask}]}],
    "generationConfig": {"responseMimeType": "application/json", "temperature": 0.2}}
import os
model = os.environ.get("LISTEN_MODEL", "gemini-3.8-flash")
req = urllib.request.Request(
    f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
    data=json.dumps(body).encode(), method="POST",
    headers={"Content-Type": "application/json", "x-goog-api-key": "set-by-proxy"})
try:
    with urllib.request.urlopen(req, timeout=300) as r:
        d = json.load(r)
except urllib.error.HTTPError as e:
    err = json.load(e).get("error", {})
    print(f"HTTP {e.code} {err.get('status')}: {err.get('message', '')[:300]}"); sys.exit(2)
text = d["candidates"][0]["content"]["parts"][0]["text"]
try:
    print(json.dumps(json.loads(text), indent=1, ensure_ascii=False))
except Exception:
    print(text)
