"""Edits scene 1: clips + Gemini voices + subtitles -> renders/scene-1.mp4.  python3 tools/build.py"""
import subprocess, wave, numpy as np, os, sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
SR = 48000; TMP = sys.argv[1]
# clip, in, out, crop (zoom, x, y as fractions of the spare room)
CUTS = [("a1", .5, 10, None), ("a2", 1.5, 6, None), ("a3", 0, 5, None), ("a4", .2, 1.5, (1.75, .42, .28)), ("a4", 1.7, 4, None), ("a5", .3, 4, None)]
HOLD, CARD = .7, 1.6
starts, t = [], 0
for _, a, b, _ in CUTS: starts.append(round(t, 3)); t += b - a
END_PIC = t + HOLD; END = END_PIC + CARD
# line, start, speaker, chunks
V = [("01-sade", .22, "S", ["Last Saturday,", "I served jollof rice", "at my own husband's wedding."]),
     ("02-guest", 5.98, "A", ["My dear, add meat.", "Is it your money?"]),
     ("03-sade", 9.65, "S", ["He told me he was in Abuja.", "For work."]),
     ("04-mc", 13.25, "M", ["Everybody, on your feet!", "The groom is here!"]),
     ("05-sade", 17.55, "S", ["That's Femi.", "That's my Femi."]),
     ("06-guest", starts[4] + .75, "A", ["Ah! My lace!"]),
     ("07-mc", starts[5] + 1.45, "M", ["Ah-ah! Groom,", "why have you stopped dancing?"])]
def load(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.float32).astype(float)
N = int(END * SR); T = np.arange(N) / SR; bed = np.zeros(N); fx = np.zeros(N); vox = np.zeros(N)
def put(bus, x, t, v=1):
    i = int(t * SR); x = x[max(0, -i):]; i = max(0, i); x = x[:max(0, N - i)]; bus[i:i + len(x)] += x * v
def rms(x): return np.sqrt((x**2).mean()) + 1e-9
def fade(x, a, b):
    x = x.copy(); n, m = int(a*SR), int(b*SR); x[:n] *= np.linspace(0, 1, n); x[-m:] *= np.linspace(1, 0, m); return x
# party sound that never stops, so the cuts don't jump, plus each clip's own sound
amb = load("clips/a1.mp4"); amb = fade(amb / rms(amb), .5, .5); k = 0
while k < END_PIC: put(bed, amb, k, .035); k += len(amb)/SR - .5
LEV = {"a1": .05, "a2": .06, "a3": .11, "a4": .05, "a5": .10}
for (c, a, b, _), s in zip(CUTS, starts):
    x = load(f"clips/{c}.mp4"); r = rms(x); a2 = max(0, a - .12); x = x[int(a2*SR):int(min(b + .12, len(x)/SR)*SR)]; put(bed, fade(x / r, .12, .12), s - (a - a2), LEV[c])
OFF, STOP = starts[2] + 3.35, starts[5] + 1.25        # glasses come off / he sees her
bed *= np.interp(T, [0, OFF, OFF + .25, starts[4], starts[4] + .3, STOP, STOP + .12, END_PIC, END_PIC + .02, END], [1, 1, .12, .12, .8, .9, .07, .07, 0, 0])
def low(t0, f, d, v):
    n = int(1.6*SR); s = np.arange(n)/SR; put(fx, np.tanh(2.5*np.sin(2*np.pi*(f*s + .8*(1 - np.exp(-s/.04))))) * np.minimum(s/.004, 1) * np.exp(-s/d), t0, v)
low(OFF, 46, .5, .42); low(STOP, 46, .5, .42); low(END_PIC, 41, .7, .32)
for t0 in (OFF + .75, OFF + 1.6, OFF + 2.4): low(t0, 58, .1, .3); low(t0 + .19, 52, .09, .2)
def clang(t0, v):
    rng = np.random.default_rng(3); n = int(.9*SR); s = np.arange(n)/SR; x = sum(np.sin(2*np.pi*f*s + i) * np.exp(-s/d) for i, (f, d) in enumerate([(1180, .16), (1735, .12), (2610, .09), (3340, .06), (690, .1)]))
    put(fx, (x/4 + rng.standard_normal(n) * np.exp(-s/.01)) * np.minimum(s/.001, 1), t0, v)
clang(starts[4] + .62, .12); clang(starts[4] + .8, .06)
def ts(x): return f"0:{int(x//60):02d}:{x%60:05.2f}"
ev = []
for name, s, who, ch in V:
    x = load(f"voices/clean/{name}.wav"); x = x / np.max(np.abs(x)); d = len(x)/SR
    if who == "M":
        X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/SR); x = np.fft.irfft(X / (1 + (260/np.maximum(f, 1))**4) / (1 + (f/4500)**4), len(x)); x /= np.max(np.abs(x))
        y = np.zeros(len(x) + int(.6*SR)); y[:len(x)] = x
        for dl, g in ((.075, .3), (.14, .2), (.23, .12), (.37, .07)): i = int(dl*SR); y[i:i + len(x)] += x*g
        x = y * .8
    put(vox, x, s, .8)
    L = [len(c) for c in ch]; e = np.abs(x[:int(d*SR)]); act = np.cumsum(e > .03); act = act / act[-1]; p = s
    for i in range(len(ch)):                                                  # share spoken time by letters, then map back through the pauses
        q = s + np.searchsorted(act, sum(L[:i + 1]) / sum(L)) / SR if i < len(ch) - 1 else s + d + .15
        ev.append((p, q, who, ch[i])); p = q
ev = [(a, min(b, ev[i + 1][0]) if i + 1 < len(ev) else b, k, c) for i, (a, b, k, c) in enumerate(ev)]
v = np.convolve(np.abs(vox), np.ones(14400)/14400, "same")[::480]; duck = 1 - .78*np.clip(np.interp(T, np.arange(len(v))*480/SR, v) / .02, 0, 1); bed *= duck
mix = np.tanh((bed + fx + vox) * 1.15); mix *= .89/np.max(np.abs(mix)); mix[-int(.4*SR):] *= np.linspace(1, 0, int(.4*SR))
w = wave.open(f"{TMP}/mix.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
col = {"S": "&H00FFFFFF", "A": "&H0099E5FF", "M": "&H0099E5FF"}; F = os.environ.get("SUBFONT", "Inter Display")
ass = f"""[Script Info]
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, Italic, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
""" + "".join(f"Style: {k},{F},68,{c},&H00101010,&H80000000,-1,{-1 if k == 'S' else 0},1,5,2,2,90,90,390,1\n" for k, c in col.items()) + f"Style: T,{F},84,&H00FFFFFF,&H00000000,&H00000000,-1,0,1,0,0,5,90,90,0,1\n" + "\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
ass += "".join(f"Dialogue: 0,{ts(a)},{ts(b)},{k},,0,0,0,,{x}\n" for a, b, k, x in ev) + f"Dialogue: 0,{ts(END_PIC + .1)},{ts(END)},T,,0,0,0,,{{\\fad(150,200)}}The Groom\\NIs My Husband\n"
open(f"{TMP}/s.ass", "w").write(ass)
fc = ""
for i, (c, a, b, z) in enumerate(CUTS):
    cr = f"crop=iw/{z[0]}:ih/{z[0]}:(iw-ow)*{z[1]}:(ih-oh)*{z[2]}," if z else ""
    fc += f"[{i}:v]trim={a}:{b},setpts=PTS-STARTPTS,{cr}scale=1080:1920:flags=lanczos,setsar=1,fps=24[v{i}];"
fc += "".join(f"[v{i}]" for i in range(len(CUTS))) + f"concat=n={len(CUTS)}:v=1:a=0,tpad=stop_mode=clone:stop_duration={HOLD},tpad=stop_mode=add:color=black:stop_duration={CARD},ass={TMP}/s.ass[o]"
cmd = ["ffmpeg", "-y", "-v", "error"] + sum([["-i", f"clips/{c[0]}.mp4"] for c in CUTS], []) + ["-i", f"{TMP}/mix.wav", "-filter_complex", fc, "-map", "[o]", "-map", f"{len(CUTS)}:a", "-t", f"{END:.3f}", "-c:v", "libx264", "-crf", "19", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "renders/scene-1.mp4"]
os.makedirs("renders", exist_ok=True); subprocess.run(cmd, check=True)
print("starts", starts, "end", round(END, 2)); [print(round(a, 2), round(b, 2), k, x) for a, b, k, x in ev]
