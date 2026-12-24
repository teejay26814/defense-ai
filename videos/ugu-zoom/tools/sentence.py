"""Records only the "mummy" sentence, in the same voice and model as the whole story. Different sentences around it, so that in some of them her voice goes up on the first syllable and falls on the second by itself.  python3 sentence.py OUT.wav VOICE MODEL [spelling of mummy]"""
import base64, json, sys, urllib.request, urllib.error, wave; from voice import KEY
M = sys.argv[4] if len(sys.argv) > 4 else "mummy"; NL = "\n\n"
LINES = [f"Not your daddy. Your {M} will cut it for soup.", f"Your {M} will cut it for soup, not your daddy!", f"{M.capitalize()} will cut it for soup.", f"Who will cut it for soup? Your {M}! Your {M} will cut it for soup.", f"No, no, your {M} will cut it for soup, not your auntie!", f"{M.capitalize()}! {M.capitalize()} will cut it for soup."]
T = f"""Read this as Ada, a 10 year old Nigerian girl from Lagos, cheeky and excited, small high voice, very strong Nigerian English accent: "this" is "dis", "the" is "di", hard T, every syllable fully said. "ugu" is oo-goo, both syllables high. In every sentence say the word mummy the Nigerian way: stress the FIRST syllable on a higher note and drop the second syllable to a lower note, like calling her: MUM-my. Never raise the second syllable. Two second pause between the lines. Contrast mummy with daddy and auntie by pushing its first syllable up high. Say only the lines:

{NL.join(LINES)}"""
b = {"contents": [{"parts": [{"text": T}]}], "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": sys.argv[2]}}}}}
r = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{sys.argv[3]}:generateContent", json.dumps(b).encode(), {"Content-Type": "application/json", "x-goog-api-key": KEY})
try: c = json.load(urllib.request.urlopen(r, timeout=100))["candidates"][0]
except urllib.error.HTTPError as e: sys.exit(f"FAILED {e.code} " + e.read().decode()[:200])
if "content" not in c: sys.exit(f"empty: {c}")
pcm = base64.b64decode(c["content"]["parts"][0]["inlineData"]["data"]); w = wave.open(sys.argv[1], "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm); w.close(); print(sys.argv[1], round(len(pcm)/48000, 1), "s")
