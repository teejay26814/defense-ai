"""Second set: the dragged "Up NEPAAA!".  python3 tools/shout_long.py"""
import base64, json, os, time, urllib.request, wave
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "voices", "long"))
KEY = os.environ.get("GEMINI_API_KEY", "dummy")
STYLE = ("You are a real {who} playing outside in Mushin, Lagos, Nigeria. Thick Nigerian street accent, not American, not British. Light has just come back after two days "
         "of blackout. SCREAM it from the chest to the whole street, wild with joy, voice almost cracking. 'Up' is quick: 'ohp'. Then 'NEH' is strong and high, and 'paaaa' is long, "
         "held open and falling at the end. The N of NEPA must be clear. Scream only this, one time:\n\n{line}")
# These voices read the instructions aloud first, so only the final shout was kept, as cut-*.wav (the times are in mix_long.py).
TAKES = [("Leda", "8 year old girl", "Up, NEPAAAA!!!"), ("Zephyr", "7 year old girl", "Up, NEPAAAA!!!"), ("Laomedeia", "6 year old girl", "Up, NEPAAAA!!!"), ("Puck", "9 year old boy", "Up, NEPAAAA!!!"),
         ("Kore", "10 year old girl", "Up, NEPAAAA!!!"), ("Leda", "9 year old boy", "Ohp NEH-paaaah!!!"), ("Zephyr", "8 year old boy", "Ohp NEH-paaaah!!!"), ("Aoede", "9 year old girl", "Up, NEPAAAA!!!")]
def rec(t):
    i, (v, who, line) = t; out = f"{i + 1}-{v.lower()}.wav"; err = ""
    if os.path.exists(out): return out + " kept"
    body = {"contents": [{"parts": [{"text": STYLE.format(who=who, line=line)}]}], "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": v}}}}}
    for m in ("gemini-3.8-flash-tts", "gemini-3.1-flash-tts-preview", "gemini-2.5-flash-preview-tts"):
        try:
            r = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent", json.dumps(body).encode(), {"Content-Type": "application/json", "x-goog-api-key": KEY})
            pcm = base64.b64decode(json.load(urllib.request.urlopen(r, timeout=30))["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
            w = wave.open(out, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm); w.close()
            return f"{out} {len(pcm) / 48000:.2f}s {m}"
        except Exception as e: err = repr(e); time.sleep(1)
    return out + " FAILED " + err
with ThreadPoolExecutor(4) as p:
    for r in p.map(rec, enumerate(TAKES)): print(r, flush=True)
