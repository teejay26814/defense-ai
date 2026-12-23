"""Records the bubble girl's lines with a Gemini voice.  python3 voice.py OUTDIR [line numbers]"""
import base64, json, os, sys, time, urllib.request, wave
from concurrent.futures import ThreadPoolExecutor
KEY = os.environ.get("GEMINI_API_KEY", "dummy")
L = ["See this ugu? Your mummy will cut it for soup. But wait! Enter my bubble, let me show you what is inside.",
     "We are going in o! See these lines? They are pipes. They carry water round the leaf.",
     "This is the skin. And you see all these small, small mouths? That is how a leaf breathes.",
     "Let's enter one! ... Wow. Each of these bags is alive. They are called cells.",
     "And these green things? That is the kitchen. They use sunlight to cook food. No gas. No NEPA.",
     "Inside the kitchen, solar panels! Packed like a stack of coins.",
     "Closer. This one is chlorophyll. It catches the light, and it is why leaves are green.",
     "And right in the middle, one single atom. Magnesium.",
     "But an atom is almost empty. Nothing... nothing... nothing... then, this! The centre of everything.",
     "Okay, hold on tight! We are going back!",
     "All of that was inside one leaf. And the whole world is full of them.",
     "So please, finish your soup."]
STYLE = "Read this as a bright, cheeky 10 year old Nigerian girl from Lagos, showing her best friend a secret. Natural Nigerian English accent, warm, playful, full of wonder, quick and lively like real talk, never slow, never like a teacher or an advert. Say only the line:\n\n"
def rec(i):
    p = f"{OUT}/{i + 1:02d}.wav"; err = ""
    if os.path.exists(p): return p + " kept"
    b = {"contents": [{"parts": [{"text": STYLE + L[i]}]}], "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Leda"}}}}}
    for m in ("gemini-3.1-flash-tts-preview", "gemini-3.1-flash-tts-preview", "gemini-3.1-flash-tts-preview"):
        try:
            r = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent", json.dumps(b).encode(), {"Content-Type": "application/json", "x-goog-api-key": KEY})
            pcm = base64.b64decode(json.load(urllib.request.urlopen(r, timeout=30))["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]); w = wave.open(p, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm); w.close(); return f"{p} {len(pcm)/48000:.2f}s {m}"
        except Exception as e: err = repr(e); time.sleep(6)
    return p + " FAILED " + err
if __name__ == "__main__":
    OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
    with ThreadPoolExecutor(3) as t:
        for r in t.map(rec, [int(k) - 1 for k in sys.argv[2:]] or range(len(L))): print(r, flush=True)
