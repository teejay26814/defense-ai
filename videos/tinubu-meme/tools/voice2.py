"""Yoruba scream takes. python3 tools/voice2.py <model> <voice> <out.wav>"""
import json, sys, base64, subprocess, urllib.request, urllib.error, os
model, voice, out = sys.argv[1:4]
text = ("TTS the following conversation. Tolu is a Yoruba man in a Lagos market. He speaks Yoruba with a heavy Yoruba accent, "
        "never an American or British accent. He sees the price of rice and screams the name Tinúbú in Yoruba tones: "
        "Ti on a mid tone, then nú and bú on high tones, the last syllable stretched into a long cracking wail.\n\n"
        "Tolu: [shocked gasp] Ehn?! Háà! [screaming in frustration] Tinúbúúú! [louder, voice cracking] TINÚBÚÚÚÚ! "
        "[wailing, desperate] Ẹ gbà mí o! Tinúbúúúúú!")
cfg = {"responseModalities": ["AUDIO"], "speechConfig": {"multiSpeakerVoiceConfig": {"speakerVoiceConfigs": [
    {"speaker": "Tolu", "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}},
    {"speaker": "Guest", "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Kore"}}}]}}}
body = {"contents": [{"parts": [{"text": text}]}], "generationConfig": cfg}
req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
    data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "dummy")})
try:
    d = json.load(urllib.request.urlopen(req, timeout=300))
    if "content" not in d["candidates"][0]: sys.exit("no audio: " + json.dumps(d["candidates"][0])[:300])
except urllib.error.HTTPError as e:
    sys.exit(f"{e.code} {json.loads(e.read())['error']['message'][:200]}")
pcm = base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
open(out + ".pcm", "wb").write(pcm)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", out + ".pcm", "-af", "alimiter=limit=0.89", out], check=True)
os.remove(out + ".pcm"); print("ok", model, voice, out)
