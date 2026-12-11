"""Gemini text-to-speech helper. The API key is added by the network proxy, never stored here.

usage: python3 tts.py <out.wav> <spec.json>
spec: {"model": "...", "prompt": "...", "voice": "Charon"}            one speaker
      {"model": "...", "prompt": "...", "speakers": {"Examiner": "Algenib", "Student": "Puck"}}
"""
import base64, json, sys, time, urllib.request, urllib.error, wave

out, spec = sys.argv[1], json.load(open(sys.argv[2]))
model = spec.get("model", "gemini-3.8-flash-tts")
if "speakers" in spec:
    speech = {"multiSpeakerVoiceConfig": {"speakerVoiceConfigs": [
        {"speaker": s, "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": v}}} for s, v in spec["speakers"].items()]}}
else:
    speech = {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": spec["voice"]}}}
if "lines" in spec:   # newer models: one text part per line, each tagged with its speaker
    parts = [{"text": t, "speechMetadata": {"speaker": who}} for who, t in spec["lines"]]
else:
    parts = [{"text": spec["prompt"]}]
body = {"contents": [{"role": "user", "parts": parts}],
        "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": speech}}
if spec.get("style"):
    body["systemInstruction"] = {"parts": [{"text": spec["style"]}]}
req = urllib.request.Request(
    f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
    data=json.dumps(body).encode(), method="POST",
    headers={"Content-Type": "application/json", "x-goog-api-key": "set-by-proxy"})
t0 = time.time()
try:
    with urllib.request.urlopen(req, timeout=300) as r:
        d = json.load(r)
except urllib.error.HTTPError as e:
    err = json.load(e).get("error", {})
    print(f"HTTP {e.code} {err.get('status')}: {err.get('message', '')[:400]}")
    sys.exit(2)
part = d["candidates"][0]["content"]["parts"][0]["inlineData"]
pcm = base64.b64decode(part["data"])
if pcm[:4] == b"RIFF":   # newer models already return a complete WAV file
    open(out, "wb").write(pcm)
    with wave.open(out) as w:
        secs = w.getnframes() / w.getframerate()
    print(f"{out}: {secs:.1f}s audio, {time.time() - t0:.1f}s, {part['mimeType']}, usage={d.get('usageMetadata', {}).get('totalTokenCount')}")
    sys.exit(0)
rate = int(part["mimeType"].split("rate=")[1].split(";")[0]) if "rate=" in part["mimeType"] else 24000
with wave.open(out, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(pcm)
print(f"{out}: {len(pcm) / 2 / rate:.1f}s audio, {time.time() - t0:.1f}s, {part['mimeType']}, usage={d.get('usageMetadata')}")
