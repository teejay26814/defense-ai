"""python3 tts.py OUT.wav VOICE MODEL : the whole Christmas narration in one take"""
import sys,json,base64,wave,urllib.request
out,voice,model=sys.argv[1:4]
P="""Read this aloud as a master storyteller. A man in his forties with a deep, rich, masculine chest voice, close to the microphone, neutral accent.
Hook the listener from the very first word: the first line is confident and a little intriguing, as if sharing a secret; "hiding among the trees" drops lower and slower. "Where are you?" is tender and aching, a Father looking for his child, not angry. The middle builds with quiet weight. "He died for ours" is soft and heavy. "He rose!" bursts with joy and power. The last two lines are warm and personal, spoken to one friend.
Brisk, alive, forward-moving pace like a gripping podcast host: about 60 seconds in all. Do not linger on ordinary words; keep pauses short, and save the only long pauses for just before "Where are you?" and just before "He rose!". Vary the pitch and speed. Never sing-song, never a movie-trailer growl.

"""+open('script.txt').read()
b={"contents":[{"parts":[{"text":P}]}],"generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":voice}}}}}
r=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",json.dumps(b).encode(),{"Content-Type":"application/json","x-goog-api-key":"dummy"})
try: j=json.load(urllib.request.urlopen(r,timeout=100))
except urllib.error.HTTPError as e: sys.exit(f"{out} {model} {e.code} {e.read().decode()[:260]}")
c=j["candidates"][0]
if "content" not in c: sys.exit(f"{out} empty {c.get('finishReason')}")
d=b"".join(base64.b64decode(p["inlineData"]["data"]) for p in c["content"]["parts"] if "inlineData" in p)
w=wave.open(out,"wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(d); w.close(); print(out,round(len(d)/48000,1),"s")
