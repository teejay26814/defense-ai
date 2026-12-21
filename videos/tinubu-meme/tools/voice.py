"""Generate Tolu's scream with Gemini TTS. Run from the project folder: python3 tools/voice.py [model]"""
import json, sys, base64, subprocess, urllib.request, urllib.error, os
MODEL = sys.argv[1] if len(sys.argv) > 1 else "gemini-2.5-flash-preview-tts"
text = ("TTS the following conversation. Tolu is a Nigerian man from Lagos with a strong Yoruba accent. "
        "He sees the new price of rice and loses it, screaming the name Tinubu in pure frustration. "
        "Pronounce Tinubu the Yoruba way: tee-NOO-boo, with a long, cracking scream on the last syllable.\n\n"
        "Tolu: [cheerful humming] Mm-hmm-mm... [sharp gasp] Ehn?! "
        "[screaming in frustration] Tinubuuuu! [louder, voice cracking] TINUBUUUUU! "
        "[desperate, almost crying] Ti-nu-buuuuu!")
cfg = {"responseModalities": ["AUDIO"], "speechConfig": {"multiSpeakerVoiceConfig": {"speakerVoiceConfigs": [
    {"speaker": "Tolu", "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Fenrir"}}},
    {"speaker": "Guest", "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Kore"}}}]}}}
body = {"contents": [{"parts": [{"text": text}]}], "generationConfig": cfg}
req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
    data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "dummy")})
try:
    d = json.load(urllib.request.urlopen(req, timeout=300))
except urllib.error.HTTPError as e:
    sys.exit(f"{e.code} {json.loads(e.read())['error']['message'][:300]}")
pcm = base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
open("voice.pcm", "wb").write(pcm)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", "voice.pcm", "assets/voice_raw.wav"], check=True)
os.remove("voice.pcm")
print("ok", MODEL)
