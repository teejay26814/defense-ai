"""Tolu's narration, Gemini TTS. Run from the project folder: python3 tools/voice.py [model]"""
import json, sys, base64, subprocess, urllib.request, urllib.error, os
MODEL = sys.argv[1] if len(sys.argv) > 1 else "gemini-3.1-flash-tts-preview"
SCRIPT = ("How to make animated reels like this, without knowing how to animate. I made this whole cartoon with code. Here's the setup. "
  "Step one: an empty folder. Open Claude Code in it and describe the video you want. "
  "Step two: the character. I sent one selfie, and it drew me as a cartoon, in code. Every eyebrow, every mouth shape, every elbow. "
  "Step three: the voice. Gemini text to speech, with a Yoruba accent. Tinúbú, not Tinubu. "
  "Step four: the timing. It reads the waveform, so his mouth follows the voice, and every scream gets a camera shake. "
  "Step five: render. One command, and HyperFrames turns the code into an MP4. "
  "That's it. Five steps, zero animation skills. Follow for part two, where I make him talk back.")
text = ("TTS the following conversation. Tolu is a confident Nigerian tech creator recording a fast Instagram tutorial. "
        "He speaks quickly and clearly with a light Nigerian accent, with no long pauses.\n\nTolu: [fast, upbeat] " + SCRIPT)
cfg = {"responseModalities": ["AUDIO"], "speechConfig": {"multiSpeakerVoiceConfig": {"speakerVoiceConfigs": [
    {"speaker": "Tolu", "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Fenrir"}}},
    {"speaker": "Guest", "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Kore"}}}]}}}
body = {"contents": [{"parts": [{"text": text}]}], "generationConfig": cfg}
req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
    data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "dummy")})
try:
    d = json.load(urllib.request.urlopen(req, timeout=300))
except urllib.error.HTTPError as e:
    sys.exit(f"{e.code} {json.loads(e.read())['error']['message'][:250]}")
c = d["candidates"][0]
if "content" not in c: sys.exit("no audio: " + json.dumps(c)[:300])
pcm = base64.b64decode(c["content"]["parts"][0]["inlineData"]["data"])
open("vo.pcm", "wb").write(pcm)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", "vo.pcm", "-af", "alimiter=limit=0.89", "assets/vo.wav"], check=True)
os.remove("vo.pcm"); print("ok", MODEL)
