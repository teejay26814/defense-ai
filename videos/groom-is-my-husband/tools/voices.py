"""Records the scene 1 lines with Gemini voices -> voices/*.wav (24 kHz)"""
import json,base64,urllib.request,wave,sys,os,concurrent.futures as cf
OUT=os.path.join(os.path.dirname(__file__),"..","voices")
SADE="Speak as a Nigerian woman of 32 from Lagos, natural Yoruba-Nigerian accent, like telling a close friend something painful. Low, tired, real, not acted, no announcer tone, quick everyday conversation speed, no long pauses. "
GUEST="Speak as a rich, bossy Nigerian auntie of 60 at a Lagos party, strong Yoruba-Nigerian accent, quick and natural. "
MC="Speak as an excited Nigerian wedding MC in Lagos on a microphone, strong Nigerian accent, loud, playful, fast. "
L=[("01-sade",SADE+"Begin calm and flat: ","Last Saturday, I served jollof rice at my own husband's wedding."),
("02-guest",GUEST+"Impatient, a little funny: ","My dear, add meat. Is it your money?"),
("03-sade",SADE+"A little bitter: ","He told me he was in Abuja. For work."),
("04-mc",MC,"Everybody, on your feet! The groom is here!"),
("05-sade",SADE+"Almost a whisper, voice starting to break: ","That's Femi. That's my Femi."),
("06-guest",GUEST+"Surprised and annoyed, because food fell on her dress: ","Ah! My lace!"),
("07-mc",MC+"Suddenly confused, slower: ","Ah-ah! Groom, why have you stopped dancing?")]
CAST={"sade":("Sulafat",),"guest":("Gacrux",),"mc":("Fenrir",)}
def go(j):
    name,voice,style,text=j
    b={"contents":[{"parts":[{"text":style+text}]}],"generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":voice}}}}}
    for k in range(3):
        try:
            r=urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-3.1-flash-tts-preview:generateContent",json.dumps(b).encode(),{"Content-Type":"application/json","x-goog-api-key":"dummy"})
            p=base64.b64decode(json.load(urllib.request.urlopen(r,timeout=30))["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
            w=wave.open(f"{OUT}/{name}-{voice}.wav","wb");w.setnchannels(1);w.setsampwidth(2);w.setframerate(24000);w.writeframes(p);w.close();return name,voice,round(len(p)/48000,2)
        except Exception as e: err=repr(e)
    return name,voice,err
jobs=[(n,v,s,t) for n,s,t in L for v in CAST[n.split("-")[1]] if not os.path.exists(f"{OUT}/{n}-{v}.wav")]
with cf.ThreadPoolExecutor(3) as ex:
    for r in ex.map(go,jobs): print(*r)
