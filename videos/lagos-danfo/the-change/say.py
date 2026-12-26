import sys,json,base64,wave,urllib.request
out,voice,model,style,text=sys.argv[1:6]
b={"contents":[{"parts":[{"text":style+"\n\n"+text}]}],"generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":voice}}}}}
try:
    r=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",json.dumps(b).encode(),{"Content-Type":"application/json","x-goog-api-key":"dummy"}); j=json.load(urllib.request.urlopen(r,timeout=100)); d=b"".join(base64.b64decode(p["inlineData"]["data"]) for p in j["candidates"][0]["content"]["parts"] if "inlineData" in p)
except Exception as e: print(out,'ERR',str(e)[:120]); sys.exit(1)
w=wave.open(out,"wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(d); w.close(); print(out,round(len(d)/48000,1),"s")
