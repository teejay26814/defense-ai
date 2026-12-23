"""Records children shouting "Up NEPA!" with Gemini voices. Skips takes that exist.  python3 tools/shout.py"""
import base64, json, os, time, urllib.request, wave
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "voices"))
KEY = os.environ.get("GEMINI_API_KEY", "dummy")
STYLE = ("Voice: an excited {who} on a street in Lagos, Nigeria, strong Nigerian accent. The electricity has just come back after a long blackout "
         "and the child is jumping and SCREAMING with joy at the top of their voice, the way every Nigerian child does. 'Up' is short, like 'ohp'. "
         "'NEPA' is said as one word, NEH-pah, both vowels short and open, stress on NEH. Loud, fast, joyful, outdoors. Shout only this:\n\n{line}")
TAKES = [("Leda", "8 year old girl"), ("Puck", "9 year old boy"), ("Zephyr", "7 year old girl"), ("Fenrir", "12 year old boy"), ("Kore", "10 year old girl"), ("Laomedeia", "6 year old girl")]
def rec(t):
    i, (v, who) = t; out = f"{i + 1}-{v.lower()}.wav"
    if os.path.exists(out): return out + " kept"
    body = {"contents": [{"parts": [{"text": STYLE.format(who=who, line="Up NEPA!!! Up NEPA!!!")}]}],
            "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": v}}}}}
    for m in ("gemini-3.1-flash-tts-preview", "gemini-2.5-flash-preview-tts", "gemini-3.8-flash-tts"):
        try:
            r = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent", json.dumps(body).encode(), {"Content-Type": "application/json", "x-goog-api-key": KEY})
            pcm = base64.b64decode(json.load(urllib.request.urlopen(r, timeout=40))["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
            w = wave.open(out, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm); w.close()
            return f"{out} {len(pcm) / 48000:.2f}s {m}"
        except Exception as e: err = repr(e); time.sleep(1)
    return out + " FAILED " + err
with ThreadPoolExecutor(3) as p:
    for r in p.map(rec, enumerate(TAKES)): print(r, flush=True)
