"""The whole story in one recording, so she is the same girl from start to finish.  python3 onetake.py OUT.wav VOICE MODEL"""
import base64, json, os, sys, urllib.request, wave; from voice import L, KEY
P = """# AUDIO PROFILE: Ada, 10 years old, born and raised in Surulere, Lagos, Nigeria. She has never left Nigeria.
# ACCENT: thick Nigerian English, the way a Lagos primary school child talks at home. Syllable-timed rhythm, every syllable given full weight, clear full vowels, "th" said as "t" or "d" ("dis", "dem", "di"), final "er" said as "ah" ("watah", "entah", "closah"), Nigerian rise and fall. NOT American. NOT British. Keep this accent in every single sentence until the end.
# STYLE: cheeky, warm, excited, telling her best friend a secret. Quick and lively. Small high child's voice. One speaker only.
# PACING: two full seconds of silence between paragraphs.
# TRANSCRIPT (say only this):

"""
b = {"contents": [{"parts": [{"text": P + "\n\n".join(L)}]}], "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": sys.argv[2]}}}}}
r = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{sys.argv[3]}:generateContent", json.dumps(b).encode(), {"Content-Type": "application/json", "x-goog-api-key": KEY})
try: pcm = base64.b64decode(json.load(urllib.request.urlopen(r, timeout=110))["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
except urllib.error.HTTPError as e: sys.exit(f"{sys.argv[2:]} FAILED {e.code} " + e.read().decode()[:300].replace("\n", " "))
w = wave.open(sys.argv[1], "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm); w.close(); print(sys.argv[1], round(len(pcm)/48000, 1), "s")
