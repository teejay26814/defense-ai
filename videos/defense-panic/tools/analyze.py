import json, sys, numpy as np, soundfile as sf
lines = {
 "l1": "So. Why did you choose a survey?",
 "l2": "Because... it was the easiest?",
 "l3": "Interesting. Very... very interesting.",
 "l4": "I should have practiced.",
}
out = {}
FPS = 30
for key, text in lines.items():
    a, sr = sf.read(f"assets/{key}.wav")
    if a.ndim > 1: a = a.mean(1)
    hop = sr // 100  # 10ms
    rms = np.array([np.sqrt(np.mean(a[i:i+hop]**2)) for i in range(0, len(a)-hop, hop)])
    thr = max(rms.max() * 0.06, 1e-4)
    voiced = rms > thr
    # segments of speech, merging gaps < 60ms
    segs = []; start = None; gap = 0
    for i, v in enumerate(voiced):
        if v:
            if start is None: start = i
            gap = 0; end = i
        elif start is not None:
            gap += 1
            if gap > 6: segs.append((start, end)); start = None
    if start is not None: segs.append((start, end))
    words = text.split()
    # assign words to segments by character weight across total voiced span
    total = sum(e - s + 1 for s, e in segs)
    weights = [len(w.strip(".?,")) + 1 for w in words]
    W = sum(weights)
    # build a cumulative voiced-time map
    timeline = [i for s, e in segs for i in range(s, e + 1)]
    res = []; acc = 0
    for w, wt in zip(words, weights):
        i0 = timeline[int(acc / W * (len(timeline) - 1))]
        acc += wt
        i1 = timeline[min(int(acc / W * (len(timeline) - 1)), len(timeline) - 1)]
        res.append({"text": w, "start": round(i0 / 100, 2), "end": round(i1 / 100 + 0.01, 2)})
    # mouth openness per video frame
    fr = []
    n = int(len(a) / sr * FPS) + 1
    for f in range(n):
        i = int(f / FPS * 100)
        seg = rms[i:i+3] if i < len(rms) else [0]
        v = float(np.mean(seg)) / rms.max()
        fr.append(round(min(1, max(0, (v - 0.05) * 1.6)), 2))
    out[key] = {"dur": round(len(a) / sr, 3), "words": res, "mouth": fr, "segs": [(s/100, e/100) for s, e in segs]}
json.dump(out, open(sys.argv[1], "w"))
for k, v in out.items(): print(k, v["dur"], v["segs"], [(w["text"], w["start"]) for w in v["words"]])
