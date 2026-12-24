"""For takes with a clear long pause between lines: cuts at the eleven longest pauses, then lifts the pitch a little by playing slightly faster (never stretched).  python cutlong.py TAKE.wav OUTDIR PITCH"""
import sys, wave, subprocess, numpy as np
a = np.frombuffer(wave.open(sys.argv[1]).readframes(-1), np.int16); x = a/32768; n = 240; on = np.where(np.sqrt((x[:len(x)//n*n].reshape(-1, n)**2).mean(1)) > .006)[0]
G = sorted(sorted([(q - p, p, q) for p, q in zip(on[:-1], on[1:])])[-11:], key=lambda g: g[1]); print("pauses", [round(g[0]*.01, 2) for g in G]); st = [on[0]] + [g[2] for g in G]; en = [g[1] for g in G] + [on[-1]]
for k, (s, t) in enumerate(zip(st, en)):
    s, t = max(0, s - 6), t + 24; r = int(24000*float(sys.argv[3])); subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", "-", "-af", f"asetrate={r},aresample=24000", f"{sys.argv[2]}/{k + 1:02d}.wav"], input=a[s*n:t*n].tobytes(), check=True)
