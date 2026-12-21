"""Generate the dialogue as one take with Gemini TTS (two voices).

Run from the project folder: python3 tools/gemini_dialog.py
Writes assets/dialog_raw.wav. The free tier allows ~10 requests a day per TTS model.
Then cut the four lines into assets/l1..l4.wav (see the README note in the commit).
"""
import json, base64, subprocess, urllib.request, os

MODEL = "gemini-3.1-flash-tts-preview"
PROF_VOICE, STUDENT_VOICE = "Algenib", "Puck"
TEXT = """TTS the following conversation between Prof and Tobi. Prof is a stern, unimpressed senior professor who speaks slowly. Tobi is a nervous final-year student.

Prof: [slowly, stern] So. [pause] Why did you choose a survey?
Tobi: [nervous, hesitant] Because... it was the easiest?
Prof: [quietly disappointed, drawn out] Interesting. [long pause] Very... very interesting.
Tobi: [panicked whisper] I should have practiced."""

cfg = {"responseModalities": ["AUDIO"], "speechConfig": {"multiSpeakerVoiceConfig": {"speakerVoiceConfigs": [
    {"speaker": "Prof", "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": PROF_VOICE}}},
    {"speaker": "Tobi", "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": STUDENT_VOICE}}}]}}}
body = {"contents": [{"parts": [{"text": TEXT}]}], "generationConfig": cfg}
req = urllib.request.Request(
    f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
    data=json.dumps(body).encode(),
    headers={"Content-Type": "application/json", "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "")})
d = json.load(urllib.request.urlopen(req, timeout=300))
pcm = base64.b64decode(d["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
open("dialog.pcm", "wb").write(pcm)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", "24000", "-ac", "1",
                "-i", "dialog.pcm", "assets/dialog_raw.wav"], check=True)
os.remove("dialog.pcm")
print("wrote assets/dialog_raw.wav")
