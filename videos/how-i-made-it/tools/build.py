"""Build 'How to make animated reels' — a step-by-step explainer on one continuous graph-paper canvas.

Run from the project folder: python3 tools/build.py
Inputs: assets/words.json (word timings), assets/mouth.json (lip-sync), assets/wave.json, assets/tolu.js.
"""
import json, html

W = json.load(open("assets/words.json"))
MOUTH = json.load(open("assets/mouth.json"))
WAVE = json.load(open("assets/wave.json"))
TOLU = open("assets/tolu.js").read()
END = 43.4
t = lambda i: round(W[i]["start"], 3)
words = [w["text"] for w in W]

# ---- headline groups: (first word, count, {word offset: "box" | "ital"})
G = [
    (0, 5, {3: "ital"}), (5, 2, {}), (7, 5, {}),
    (12, 5, {4: "ital"}), (17, 2, {1: "box"}), (19, 3, {}),
    (22, 2, {}), (24, 3, {}), (27, 5, {1: "box", 2: "box"}), (32, 6, {}),
    (38, 2, {}), (40, 2, {1: "ital"}), (42, 4, {3: "ital"}), (46, 9 - 1, {6: "ital"}), (54, 3, {}), (57, 3, {}), (60, 2, {}),
    (62, 2, {}), (64, 2, {1: "ital"}), (66, 2, {0: "box"}), (68, 4, {}), (72, 3, {0: "ital"}),
    (75, 2, {}), (77, 2, {1: "ital"}), (79, 4, {}), (83, 6, {}), (89, 3, {}), (92, 4, {}),
    (96, 2, {}), (98, 1, {0: "ital"}), (99, 3, {}), (102, 3, {0: "box"}), (105, 4, {}),
    (109, 2, {}), (111, 2, {}), (113, 3, {0: "ital"}),
    (116, 4, {}), (120, 6, {}),
]
assert sum(n for _, n, _ in G) == len(words), (sum(n for _, n, _ in G), len(words))

head_html, head_js = [], []
for gi, (i0, n, acc) in enumerate(G):
    start = 0 if gi == 0 else round(t(i0) - 0.05, 3)
    nxt = round(t(G[gi + 1][0]) - 0.05, 3) if gi + 1 < len(G) else END
    spans = []
    for k in range(n):
        cls = "w " + acc.get(k, "")
        spans.append(f'<span id="h{gi}w{k}" class="{cls.strip()}">{html.escape(words[i0 + k])}</span>')
        if gi > 0:
            head_js.append(f'word("#h{gi}w{k}", {t(i0 + k)}, {round(max(0.04, min(0.12, nxt - t(i0 + k) - 0.02)), 3)});')
    head_html.append(f'<div id="h{gi}" class="clip head" data-start="{start}" data-duration="{round(nxt - start, 3)}">{" ".join(spans)}</div>')

# ---- sections: each is a 1080-wide panel on the board; the camera glides between them
SECTIONS = [("hook", 0), ("one", 22), ("two", 38), ("three", 62), ("four", 75), ("five", 96), ("recap", 109), ("follow", 116)]
SEC_T = [0.0] + [round(t(i) - 0.3, 3) for _, i in SECTIONS[1:]]

bars = "".join(f'<i style="height:{max(6, v * 150):.0f}px"></i>' for v in WAVE)
steps = ["Empty folder + Claude Code", "One selfie, a cartoon in code", "Gemini voice, Yoruba accent", "Lip-sync + camera shake", "One command to render"]

panels = {
"hook": f'''
  <div class="phone big" id="hook-phone"><video id="hook-video" class="clip" src="assets/tinubu.mp4" muted playsinline data-start="0" data-duration="{SEC_T[1] + 0.6}" data-media-start="12.4"></video></div>
  <div class="sticky" id="hook-tag" style="left: 590px; top: 640px;"><b>0</b> animators</div>
  <div class="sticky blue" id="hook-tag2" style="left: 590px; top: 820px;">100% <b>code</b></div>''',
"one": f'''
  <div class="card folder" id="one-folder"><div class="fold-ico"></div><div><b>tinubu-meme/</b><span>empty folder</span></div></div>
  <div class="card win" id="one-win">
    <div class="bar"><i></i><i></i><i></i><span>Claude Code</span></div>
    <div class="prompt" id="one-prompt"><span id="one-typed">Make a funny 2D cartoon: a Lagos man sees the price of rice and screams Tinubu</span><em id="one-caret"></em></div>
    <div class="reply" id="one-reply">On it. Drawing the market, writing the scenes…</div>
  </div>''',
"two": '''
  <div class="card selfie" id="two-selfie"><div class="cam"></div><b>selfie.jpg</b></div>
  <div class="arrow" id="two-arrow"></div>
  <div class="card sheet" id="two-sheet"><img src="assets/tolu-sheet.png" alt="" data-layout-ignore /></div>
  <div class="chip" id="two-c1" style="left: 140px; top: 1000px;">eyebrows</div>
  <div class="chip" id="two-c2" style="left: 400px; top: 1000px;">mouth shapes</div>
  <div class="chip" id="two-c3" style="left: 700px; top: 1000px;">elbows</div>''',
"three": f'''
  <div class="card dark voice" id="three-voice"><div class="vl">Gemini text-to-speech</div><div class="vn">Fenrir · Yoruba accent</div><div class="wave">{bars}</div></div>
  <div class="say good" id="three-good">Tinúbú <b>✓</b></div>
  <div class="say bad" id="three-bad">Tinubu <b>✗</b></div>''',
"four": f'''
  <div class="card frames" id="four-frames"><img src="assets/f-stare.jpg" alt="" /><img src="assets/f-scream.jpg" alt="" /></div>
  <div class="card dark wavebox" id="four-wave"><div class="wave">{bars}</div><b id="four-head"></b><span>mouth follows the voice</span></div>
  <div class="chip red" id="four-shake" style="left: 620px; top: 560px;">+ camera shake</div>''',
"five": '''
  <div class="card dark term" id="five-term">
    <div class="bar"><i></i><i></i><i></i><span>terminal</span></div>
    <div class="tl">$ npx hyperframes render</div>
    <div class="tl dim">Rendering 773 frames · 1080×1920</div>
    <div class="pbar"><b id="five-fill"></b></div>
  </div>
  <div class="card file" id="five-file"><div class="mp4">MP4</div><div><b>tinubu-meme.mp4</b><span>25.8 s · ready to post</span></div></div>''',
"recap": "".join(f'<div class="step" id="rc{i}" style="top: {560 + i * 116}px;"><i id="rc{i}-tick"></i><span>{i + 1}. {s}</span></div>' for i, s in enumerate(steps)),
"follow": '''
  <div class="card follow" id="fw-card">
    <div class="av"><img src="assets/tolu-sheet.png" alt="" data-layout-ignore /></div>
    <b>Part 2</b>
    <span>I make him talk back</span>
    <div class="btn" id="fw-btn">Follow</div>
  </div>''',
}
board = "".join(f'<section class="panel" style="left: {k * 1080}px;" id="p-{name}">{panels[name]}</section>' for k, (name, _) in enumerate(SECTIONS))

# ---- beats inside each panel
beats = f'''
  // hook: the cartoon is already playing on frame 0; two notes stick on
  tl.set(["#hook-tag", "#hook-tag2"], {{ opacity: 1 }}, 0);
  tl.fromTo("#hook-tag", {{ rotation: -6 }}, {{ rotation: -2, duration: 0.3 }}, 0);
  tl.fromTo("#hook-phone", {{ scale: 1 }}, {{ scale: 1.04, duration: {SEC_T[1]}, ease: "none" }}, 0);
  // step one: empty folder, then Claude Code and a typed prompt
  pop("#one-folder", {SEC_T[1] + 0.35});
  pop("#one-win", {t(27)});
  tl.fromTo("#one-typed", {{ "--n": 0 }}, {{ "--n": 1, duration: 1.4, ease: "none" }}, {t(28)});
  pop("#one-reply", {t(33)});
  // step two: a selfie becomes a cartoon
  pop("#two-selfie", {SEC_T[2] + 0.4});
  pop("#two-arrow", {t(47)});
  pop("#two-sheet", {t(48)});
  pop("#two-c1", {t(55)}); pop("#two-c2", {t(57)}); pop("#two-c3", {t(60)});
  // step three: the voice
  pop("#three-voice", {t(64)});
  tl.fromTo("#three-voice .wave i", {{ scaleY: 0.1 }}, {{ scaleY: 1, duration: 0.5, stagger: 0.01, ease: "power2.out" }}, {t(66)});
  pop("#three-good", {t(72)}); pop("#three-bad", {t(73)});
  tl.fromTo("#three-bad", {{ "--s": 0 }}, {{ "--s": 1, duration: 0.25 }}, {t(74)});
  // step four: the timing
  pop("#four-wave", {t(79)});
  tl.fromTo("#four-head", {{ x: 0 }}, {{ x: 680, duration: {round(t(96) - t(80), 2)}, ease: "none" }}, {t(80)});
  pop("#four-frames", {t(84)});
  pop("#four-shake", {t(94)});
  tl.to("#four-frames img:nth-child(2)", {{ x: 6, duration: 0.05, yoyo: true, repeat: 7 }}, {t(95)});
  // step five: render
  pop("#five-term", {t(99)});
  tl.fromTo("#five-fill", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 1.6, ease: "power1.inOut" }}, {t(100)});
  pop("#five-file", {t(107)});
  // recap: every step gets its tick
  {"".join(f'pop("#rc{i}", {round(SEC_T[6] + 0.3 + i * 0.12, 3)}); tl.fromTo("#rc{i}-tick", {{ scale: 0 }}, {{ scale: 1, duration: 0.18, ease: "back.out(3)" }}, {round(t(111) + i * 0.13, 3)});' for i in range(5))}
  // follow
  pop("#fw-card", {SEC_T[7] + 0.35});
  tl.fromTo("#fw-btn", {{ scale: 1 }}, {{ scale: 1.08, duration: 0.25, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {t(119)});
'''

# ---- Tolu presents: where he stands and what he does, per moment
spots = [("right", 0), ("left", 1), ("right", 2), ("left", 3), ("right", 4), ("left", 5), ("right", 6), ("center", 7)]
SPOT_X = {"left": -330, "right": 330, "center": 0}
cues = [
    (0.0, dict(arm="point", eyes="open", brows="up")),
    (t(12), dict(arm="none", eyes="happy")), (t(19), dict(eyes="open", arm="palm")),
    (t(27), dict(arm="point")), (t(38), dict(arm="none", brows="raised")),
    (t(48), dict(eyes="happy", brows="up")), (t(55), dict(eyes="open", arm="point")),
    (t(64), dict(arm="none", brows="neutral")), (t(72), dict(mouth="scream", eyes="squeeze", brows="worried")),
    (t(73), dict(mouth="talk", eyes="open", brows="raised")),
    (t(79), dict(arm="point", brows="neutral")), (t(91), dict(eyes="wide")), (t(96), dict(eyes="open", arm="palm")),
    (t(109), dict(arm="none", eyes="happy", brows="up")), (t(116), dict(arm="point", eyes="open")),
    (END - 0.9, dict(arm="none", eyes="happy", mouth="smile")),
]
VARIANTS = dict(arm=["point", "palm", "head"], brows=["neutral", "up", "raised", "worried", "skeptic"],
                eyes=["open", "happy", "wide", "side", "squeeze"], mouth=["talk", "smile", "o", "scream", "flat"])
cue_js = []
for tm, ch in cues:
    for part, val in ch.items():
        for v in VARIANTS[part]:
            cue_js.append(f'tl.set("#tolu-{part}-{v}", {{ opacity: {1 if v == val else 0} }}, {round(tm, 3)});')
    if ch.get("arm") not in (None, "none"):
        cue_js.append(f'tl.fromTo("#tolu-arm-{ch["arm"]}", {{ rotation: 10 }}, {{ rotation: 0, transformOrigin: "100% 100%", duration: 0.25, ease: "back.out(2)", immediateRender: false }}, {round(tm, 3)});')
for k, (spot, si) in enumerate(spots):
    tm = SEC_T[si]
    cue_js.append(f'tl.to("#tolu-wrap", {{ x: {SPOT_X[spot]}, duration: {0.01 if k == 0 else 0.4}, ease: "power3.inOut" }}, {tm});')
    if k:
        cue_js.append(f'tl.fromTo("#tolu-pop", {{ y: 0 }}, {{ y: 30, duration: 0.15, yoyo: true, repeat: 1, ease: "power2.in", immediateRender: false }}, {tm});')

reel = f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; background: #ffffff; }}
    #board {{ position: absolute; left: 0; top: 0; width: {len(SECTIONS) * 1080}px; height: 1920px;
      background-color: #ffffff;
      background-image: linear-gradient(#e9eef6 2px, transparent 2px), linear-gradient(90deg, #e9eef6 2px, transparent 2px);
      background-size: 60px 60px; }}
    .panel {{ position: absolute; top: 0; width: 1080px; height: 1920px; }}
    .head {{ position: absolute; left: 120px; width: 768px; top: 300px; height: 210px; display: flex; flex-wrap: wrap; align-content: flex-end;
      column-gap: 0.25em; font-family: "Nunito", sans-serif; font-weight: 800; font-size: 66px; line-height: 1.12; color: #10131f; }}
    .head .w {{ display: inline-block; }}
    .head .box {{ border: 4px solid #10131f; border-radius: 12px; padding: 0 12px; background: #ffffff; }}
    .head .ital {{ font-family: "EB Garamond", serif; font-style: italic; font-weight: 700; font-size: 76px; color: #2557d6; }}

    .card {{ position: absolute; border: 5px solid #1d1d2b; border-radius: 28px; background: #ffffff; box-shadow: 0 16px 36px rgba(31, 47, 87, 0.16); opacity: 0; }}
    .card.dark {{ background: #141a2e; color: #e8edf8; }}
    .bar {{ display: flex; align-items: center; gap: 10px; padding: 20px 26px; border-bottom: 3px solid #e6ebf4; }}
    .dark .bar {{ border-color: #252d47; }}
    .bar i {{ width: 16px; height: 16px; border-radius: 50%; background: #c9d3e3; }}
    .bar span {{ margin-left: 10px; font: 800 28px "Nunito", sans-serif; color: #5b6785; }}

    .phone {{ position: absolute; border: 10px solid #1d1d2b; border-radius: 44px; overflow: hidden; background: #000; }}
    .phone.big {{ left: 150px; top: 560px; width: 400px; height: 711px; }}
    .phone video {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
    .sticky {{ position: absolute; padding: 22px 30px; border: 5px solid #1d1d2b; border-radius: 18px; background: #ffd166; font: 800 46px "Nunito", sans-serif; color: #10131f; opacity: 0; }}
    .sticky b {{ font-family: "EB Garamond", serif; font-style: italic; font-size: 60px; }}
    .sticky.blue {{ background: #dbe6ff; }}

    .folder {{ left: 140px; top: 600px; width: 760px; height: 170px; display: flex; align-items: center; gap: 34px; padding: 0 40px; }}
    .fold-ico {{ width: 110px; height: 84px; border-radius: 12px; background: #2557d6; position: relative; }}
    .fold-ico::before {{ content: ""; position: absolute; left: 0; top: -16px; width: 50px; height: 22px; border-radius: 8px 8px 0 0; background: #2557d6; }}
    .folder b {{ display: block; font: 800 44px "JetBrains Mono", monospace; color: #10131f; }}
    .folder span {{ font: 700 30px "Nunito", sans-serif; color: #7a86a3; }}
    .win {{ left: 140px; top: 820px; width: 760px; height: 420px; }}
    .prompt {{ margin: 28px; padding: 22px 26px; border: 4px solid #2557d6; border-radius: 18px; font: 700 32px/1.35 "Nunito", sans-serif; color: #10131f; min-height: 150px; }}
    #one-typed {{ --n: 0; display: inline; -webkit-mask-image: linear-gradient(90deg, #000 calc(var(--n) * 100%), transparent calc(var(--n) * 100% + 1%)); }}
    #one-caret {{ display: inline-block; width: 4px; height: 38px; margin-left: 4px; background: #2557d6; vertical-align: middle; }}
    .reply {{ margin: 0 28px; padding: 18px 24px; border-radius: 18px; background: #eef2f8; font: 700 30px "Nunito", sans-serif; color: #1f2f57; opacity: 0; position: relative; }}

    .selfie {{ left: 140px; top: 600px; width: 260px; height: 330px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 22px; }}
    .cam {{ width: 110px; height: 80px; border-radius: 16px; background: #1f2f57; position: relative; }}
    .cam::after {{ content: ""; position: absolute; left: 32px; top: 18px; width: 46px; height: 46px; border-radius: 50%; background: #9fd0f5; border: 6px solid #ffffff; box-sizing: border-box; }}
    .selfie b {{ font: 800 30px "JetBrains Mono", monospace; }}
    .arrow {{ position: absolute; left: 420px; top: 740px; width: 90px; height: 12px; background: #10131f; border-radius: 6px; opacity: 0; }}
    .arrow::after {{ content: ""; position: absolute; right: -6px; top: -14px; border-left: 30px solid #10131f; border-top: 20px solid transparent; border-bottom: 20px solid transparent; }}
    .sheet {{ left: 530px; top: 560px; width: 410px; height: 410px; overflow: hidden; background: #eef2f8; }}
    .sheet img {{ position: absolute; left: -8px; top: -20px; width: 1050px; height: 420px; }}
    .chip {{ position: absolute; padding: 16px 26px; border: 4px solid #1d1d2b; border-radius: 40px; background: #ffffff; font: 800 32px "Nunito", sans-serif; color: #10131f; opacity: 0; }}
    .chip.red {{ background: #ffe1e1; }}

    .voice {{ left: 140px; top: 580px; width: 760px; height: 380px; padding: 34px 40px; }}
    .vl {{ font: 800 30px "Nunito", sans-serif; color: #8f9bbd; }}
    .vn {{ margin-top: 8px; font: 800 44px "Nunito", sans-serif; color: #ffffff; }}
    .wave {{ display: flex; align-items: center; gap: 4px; height: 180px; margin-top: 24px; }}
    .wave i {{ flex: 1; background: #7cc4ff; border-radius: 3px; }}
    .say {{ position: absolute; top: 1010px; padding: 18px 32px; border: 5px solid #1d1d2b; border-radius: 22px; font: 400 64px "Archivo Black", sans-serif; opacity: 0; --s: 0; }}
    .say.good {{ left: 140px; background: #d8f5dd; color: #1f7a33; }}
    .say.bad {{ left: 560px; background: #ffe1e1; color: #b32626; }}
    .say.bad::after {{ content: ""; position: absolute; left: 20px; right: 70px; top: 52%; height: 8px; background: #e03131; transform: scaleX(var(--s)); transform-origin: 0 50%; }}

    .wavebox {{ left: 140px; top: 560px; width: 760px; height: 300px; padding: 24px 30px; }}
    .wavebox b {{ position: absolute; left: 30px; top: 36px; width: 6px; height: 190px; border-radius: 3px; background: #ffd166; }}
    .wavebox span {{ position: absolute; left: 30px; bottom: 18px; font: 800 28px "Nunito", sans-serif; color: #8f9bbd; }}
    .wavebox .wave {{ margin-top: 0; }}
    .frames {{ left: 140px; top: 900px; width: 760px; height: 360px; display: flex; gap: 14px; padding: 14px; overflow: hidden; }}
    .frames img {{ flex: 1; width: 0; height: 100%; object-fit: cover; border-radius: 16px; }}

    .term {{ left: 140px; top: 580px; width: 760px; height: 400px; font-family: "JetBrains Mono", monospace; }}
    .tl {{ padding: 26px 36px 0; font-weight: 700; font-size: 34px; color: #e8edf8; }}
    .tl.dim {{ color: #8f9bbd; font-size: 28px; }}
    .pbar {{ margin: 40px 36px 0; height: 36px; border-radius: 18px; background: #252d47; overflow: hidden; }}
    .pbar b {{ display: block; height: 100%; background: #7cc4ff; transform-origin: 0 50%; }}
    .file {{ left: 140px; top: 1020px; width: 760px; height: 170px; display: flex; align-items: center; gap: 30px; padding: 0 36px; }}
    .mp4 {{ width: 100px; height: 110px; border-radius: 14px; background: #e03131; color: #ffffff; font: 400 30px "Archivo Black", sans-serif; display: flex; align-items: center; justify-content: center; }}
    .file b {{ display: block; font: 800 38px "JetBrains Mono", monospace; color: #10131f; }}
    .file span {{ font: 700 30px "Nunito", sans-serif; color: #2b9348; }}

    .step {{ position: absolute; left: 140px; width: 760px; height: 96px; display: flex; align-items: center; gap: 26px; padding: 0 28px;
      border: 4px solid #1d1d2b; border-radius: 22px; background: #ffffff; font: 800 34px "Nunito", sans-serif; color: #10131f; opacity: 0; }}
    .step i {{ width: 48px; height: 48px; flex: none; border-radius: 50%; background: #2b9348; position: relative; }}
    .step i::after {{ content: ""; position: absolute; left: 16px; top: 8px; width: 12px; height: 22px; border-right: 6px solid #ffffff; border-bottom: 6px solid #ffffff; transform: rotate(40deg); }}

    .follow {{ left: 190px; top: 580px; width: 700px; height: 560px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 14px; }}
    .follow .av {{ width: 170px; height: 170px; border-radius: 50%; background: #eef2f8; border: 6px solid #1d1d2b; overflow: hidden; position: relative; }}
    .follow .av img {{ position: absolute; left: -116px; top: -14px; width: 1600px; height: 640px; }}
    .follow b {{ font: 400 76px "Archivo Black", sans-serif; color: #10131f; }}
    .follow span {{ font: 800 38px "Nunito", sans-serif; color: #5b6785; }}
    .btn {{ margin-top: 16px; padding: 20px 70px; border-radius: 40px; background: #2557d6; color: #ffffff; font: 800 40px "Nunito", sans-serif; }}

    #tolu-svg {{ position: absolute; left: 0; top: 1210px; width: 1080px; height: 900px; overflow: visible; }}
  </style>
  <div id="root" data-composition-id="reel" data-width="1080" data-height="1920">
    <div id="board">{board}</div>
    {"".join(head_html)}
    <svg id="tolu-svg" data-layout-ignore viewBox="0 0 1080 900"><g transform="translate(540 330) scale(1.15)"><g id="tolu-wrap"><g id="tolu-pop"><g id="tolu-place"></g></g></g></g></svg>
  </div>
  <script>
    {TOLU}
    document.getElementById("tolu-place").innerHTML = toluRig("tolu");
    const MOUTH = {json.dumps(MOUTH, separators=(",", ":"))};
    const tl = gsap.timeline({{ paused: true }});
    function word(sel, at, dur) {{ tl.fromTo(sel, {{ opacity: 0.16, y: 10 }}, {{ opacity: 1, y: 0, duration: dur, ease: "power3.out" }}, at); }}
    function pop(sel, at) {{ tl.fromTo(sel, {{ opacity: 0, y: 24, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.24, ease: "back.out(1.8)" }}, at); }}

    // the camera glides across one continuous canvas
    {" ".join(f'tl.to("#board", {{ x: {-k * 1080}, duration: 0.5, ease: "power3.inOut" }}, {SEC_T[k]});' for k in range(1, len(SECTIONS)))}
    {" ".join(head_js)}
    {beats}

    // presenter: lip-sync, blinks, cues
    tl.set("#tolu-mouth-talk", {{ transformOrigin: "50% 0%", scaleY: 0.14 }}, 0);
    MOUTH.forEach((m, i) => tl.set("#tolu-mouth-talk", {{ scaleY: 0.14 + 0.86 * m }}, i / 30));
    {" ".join(cue_js)}
    {" ".join(f'tl.to("#tolu-eyes-open", {{ scaleY: 0.1, transformOrigin: "50% 50%", duration: 0.06 }}, {b}); tl.to("#tolu-eyes-open", {{ scaleY: 1, duration: 0.08 }}, {b + 0.06});' for b in [2.9, 6.9, 11.6, 15.0, 19.9, 25.7, 29.0, 33.4, 38.9])}
    tl.fromTo("#tolu-pop", {{ rotation: 0 }}, {{ rotation: 2, transformOrigin: "50% 100%", duration: 1.1, ease: "sine.inOut", yoyo: true, repeat: 37 }}, 0);

    window.__timelines["reel"] = tl;
  </script>
</template>
'''
open("compositions/reel.html", "w").write(reel)

index = f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #ffffff; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
      <div id="reel" data-composition-id="reel" data-composition-src="compositions/reel.html" data-start="0" data-duration="{END}"
        data-track-index="0" data-track-kind="graphics" data-width="1080" data-height="1920"></div>
      <audio id="vo" class="clip" src="assets/vo.wav" data-start="0" data-duration="42.72" data-track-index="1" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
'''
open("index.html", "w").write(index)
print("built", len(G), "headline groups; sections at", SEC_T)
