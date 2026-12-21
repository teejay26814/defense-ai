"""Build the 'cartoons with code' reel: compositions/reel.html + index.html.

Run from the project folder: python3 tools/build.py
Inputs: assets/words.json (word timings), assets/mouth.json (lip-sync envelope),
assets/wave.json (waveform bars), assets/tolu.js (presenter rig).
"""
import json, html

W = json.load(open("assets/words.json"))
MOUTH = json.load(open("assets/mouth.json"))
WAVE = json.load(open("assets/wave.json"))
TOLU = open("assets/tolu.js").read()
VO_START = 0.15          # narration starts here on the video clock
END = 27.2               # total length

def t(i):  # start of word i on the video clock
    return round(W[i]["start"] + VO_START, 3)

# ---- headline groups: (first word index, number of words, words to accent, words to strike)
words = [w["text"] for w in W]
words[51] = "synced"
words[70] = "CARTOON"   # the CTA keyword
groups = [
    (0, 5, [3, 4], [3, 4]), (5, 4, [], []),
    (9, 5, [], []), (14, 2, [1], []),
    (16, 3, [], []), (19, 2, [], []), (21, 2, [], []),
    (23, 4, [3], []), (27, 3, [], []),
    (30, 4, [], []), (34, 2, [1], []),
    (36, 3, [], []), (39, 4, [0, 1], []),
    (43, 4, [], []), (47, 4, [0, 1], []),
    (51, 3, [2], []), (54, 3, [], []),
    (57, 3, [], []), (60, 2, [1], []),
    (62, 4, [0, 1], []), (66, 3, [0], []),
    (69, 2, [1], []), (71, 4, [], []), (75, 3, [2], []),
]
assert sum(n for _, n, _, _ in groups) == len(words), (sum(n for _, n, _, _ in groups), len(words))

head_html, head_js = [], []
for gi, (i0, n, acc, strike) in enumerate(groups):
    start = 0 if gi == 0 else round(t(i0) - 0.06, 3)
    nxt = t(groups[gi + 1][0]) - 0.06 if gi + 1 < len(groups) else END
    spans = []
    for k in range(n):
        cls = "w" + (" acc" if k in acc else "") + (" strike" if k in strike else "")
        spans.append(f'<span id="h{gi}w{k}" class="{cls}">{html.escape(words[i0 + k])}</span>')
        if gi == 0: continue  # the hook is fully on screen from frame 0
        head_js.append(f'word("#h{gi}w{k}", {t(i0 + k)}, {round(max(0.04, min(0.12, nxt - t(i0 + k) - 0.02)), 3)});')
    head_html.append(
        f'<div id="h{gi}" class="clip head" data-start="{start}" data-duration="{round(nxt - start, 3)}">{" ".join(spans)}</div>')
    if strike:
        head_js.append(f'tl.fromTo("#h{gi} .strike", {{ "--s": 0 }}, {{ "--s": 1, duration: 0.25, ease: "power2.out" }}, {t(i0) + 0.45});')

# ---- middle cards: id, start word index, end (next card start), inner html
def card_window(i_start, i_end):
    s = 0 if i_start == 0 else round(t(i_start) - 0.12, 3)
    e = round(t(i_end) - 0.12, 3) if i_end is not None else END
    return s, round(e - s, 3)

code_lines = [
    '<span class="k">function</span> <span class="f">shot</span>(t, px, py, s) {',
    '  tl.<span class="f">set</span>(<span class="s">"#cam"</span>, {',
    '    x: <span class="n">540</span> - px * s,',
    '    y: <span class="n">760</span> - py * s, scale: s',
    '  }, t);',
    '}',
    '<span class="f">shot</span>(<span class="n">0.38</span>, <span class="n">770</span>, <span class="n">760</span>, <span class="n">1.65</span>); <span class="c">// examiner</span>',
    '<span class="f">lips</span>(<span class="s">"#ex-mouth"</span>, L1, MOUTH.l1);',
]
bars = "".join(
    f'<i style="height:{max(6, min(150, v * 900)):.0f}px"></i>' for v in WAVE)
cards = [
    ("c-tl", 0, 9, f'''
      <div class="card light">
        <div class="tl-ruler"><span>0:00</span><span>0:01</span><span>0:02</span><span>0:03</span></div>
        {''.join(f'<div class="tl-row"><b>{n}</b><div class="tl-track">{"".join(f"<em style=left:{x}%></em>" for x in xs)}</div></div>' for n, xs in [("Head", [8, 30, 55, 80]), ("Arm", [12, 40, 62]), ("Mouth", [5, 18, 26, 37, 49, 58, 71, 86]), ("Eyes", [20, 64])])}
        <svg class="xmark" viewBox="0 0 100 100" preserveAspectRatio="none"><path id="c-tl-x1" d="M8 8 L92 92" /><path id="c-tl-x2" d="M92 8 L8 92" /></svg>
        <div class="cap">Hours of keyframes, by hand.</div>
      </div>'''),
    ("c-code", 9, 16, f'''
      <div class="card dark">
        <div class="dots"><i></i><i></i><i></i><span>scene.html</span></div>
        <pre>{''.join(f'<div id="code-l{i}" class="ln">{l}</div>' for i, l in enumerate(code_lines))}</pre>
      </div>'''),
    ("c-no1", 16, 19, '<div class="card icon"><svg viewBox="0 0 200 200"><path d="M40 160 L52 120 L140 32 L168 60 L80 148 Z" class="ic" /><path d="M130 42 L158 70" class="ic" /></svg><div class="cap">Drawing app</div><div class="no"></div></div>'),
    ("c-no2", 19, 21, '<div class="card icon"><svg viewBox="0 0 200 200"><rect x="24" y="60" width="152" height="80" rx="10" class="ic" /><path d="M24 100 L176 100 M70 60 L70 140" class="ic" /><path d="M110 78 l10 10 l-10 10 l-10 -10 Z M150 110 l10 10 l-10 10 l-10 -10 Z" class="ic fill" /></svg><div class="cap">Timeline</div><div class="no"></div></div>'),
    ("c-no3", 21, 23, '<div class="card icon"><svg viewBox="0 0 200 200"><circle cx="100" cy="70" r="30" class="ic" /><path d="M44 170 Q50 112 100 112 Q150 112 156 170" class="ic" /></svg><div class="cap">Animator</div><div class="no"></div></div>'),
    ("c-chat", 23, 30, '''
      <div class="card light chat">
        <div id="chat-you" class="bubble you">Can you create cartoon videos? With code.</div>
        <div id="chat-claude" class="bubble ai"><b>Claude</b>Yes. Drawing the characters now.</div>
        <div id="chat-typing" class="bubble ai typing"><i></i><i></i><i></i></div>
      </div>'''),
    ("c-draw", 30, 36, '''
      <div class="card photo">
        <img src="assets/frame-wide.jpg" alt="" />
        <div id="draw-strip" class="strip">&lt;path d="M610 980 L622 868 Q634 822 700 812 …" /&gt;</div>
      </div>'''),
    ("c-me", 36, 43, '<div class="card photo sheet"><img src="assets/tolu-sheet.png" alt="" data-layout-ignore /></div>'),
    ("c-voice", 43, 51, f'''
      <div class="card dark voice">
        <div class="vlabel">Gemini TTS</div>
        <div class="vname">Algenib <span>examiner</span></div>
        <div class="wave">{bars}</div>
        <div class="vname">Puck <span>student</span></div>
      </div>'''),
    ("c-lips", 51, 57, f'''
      <div class="card photo lips">
        <img src="assets/frame-examiner.jpg" alt="" />
        <div class="wave mini">{bars}<b id="lips-head"></b></div>
      </div>'''),
    ("c-render", 57, 62, '''
      <div class="card dark term">
        <div class="dots"><i></i><i></i><i></i><span>terminal</span></div>
        <div class="tline">$ npx hyperframes render</div>
        <div class="tline dim">Capturing 420 frames at 1080×1920</div>
        <div class="bar"><b id="render-fill"></b></div>
        <div id="render-done" class="tline ok">✓ defense-panic.mp4 · 14.0s</div>
      </div>'''),
    ("c-result", 62, 69, '''
      <div class="card result">
        <div class="phone"><video id="cartoon" class="clip" src="assets/cartoon.mp4" muted playsinline
          data-start="__RS__" data-duration="__RD__" data-media-start="2.9"></video></div>
        <div class="stats">
          <div id="stat-1" class="stat"><b>14s</b><span>of cartoon</span></div>
          <div id="stat-2" class="stat"><b class="zero">0</b><span>drawing skills</span></div>
        </div>
      </div>'''),
    ("c-cta", 69, None, '''
      <div class="card light cta">
        <div class="cta-title">Comments</div>
        <div class="crow"><i class="av a1"></i><div><b>ada.builds</b>how is this code??</div></div>
        <div class="crow"><i class="av a2"></i><div><b>kemi_ux</b>need this for my channel</div></div>
        <div class="crow you"><i class="av a3"></i><div class="cinput"><span id="cta-typed">CARTOON</span><em id="cta-caret"></em></div></div>
        <div id="cta-sent" class="sent">Prompt sent to your DMs</div>
      </div>'''),
]

card_html, card_js = [], []
for cid, i0, i1, inner in cards:
    s, d = card_window(i0, i1)
    if cid == "c-result":
        inner = inner.replace("__RS__", str(s)).replace("__RD__", str(d))
    card_html.append(f'<div id="{cid}" class="cardhost" data-layout-allow-overflow><div id="{cid}-in" class="card-in">{inner}</div></div>')
    card_js.append(f'cardIn("#{cid}-in", {s}, {round(s + d, 3)});')

# card-specific beats
beats = f'''
  // timeline card: the red X draws on "After Effects"
  tl.fromTo("#c-tl-x1", {{ strokeDashoffset: 140 }}, {{ strokeDashoffset: 0, duration: 0.18, ease: "power2.out" }}, {t(3) + 0.35});
  tl.fromTo("#c-tl-x2", {{ strokeDashoffset: 140 }}, {{ strokeDashoffset: 0, duration: 0.18, ease: "power2.out" }}, {t(3) + 0.5});
  // code types on line by line
  {"".join(f'tl.fromTo("#code-l{i}", {{ opacity: 0, x: -10 }}, {{ opacity: 1, x: 0, duration: 0.12, ease: "power2.out" }}, {round(t(9) + 0.05 + i * 0.2, 3)});' for i in range(len(code_lines)))}
  // each "no": the slash lands
  {"".join(f'tl.fromTo("#c-no{k} .no", {{ scale: 1.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.16, ease: "back.out(2)" }}, {t(i) + 0.12});' for k, i in [(1, 16), (2, 19), (3, 21)])}
  // chat: you ask, Claude types, answers
  tl.fromTo("#chat-you", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.2, ease: "power3.out" }}, {t(23) + 0.05});
  tl.fromTo("#chat-typing", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.12 }}, {t(24) + 0.05});
  tl.to("#chat-typing", {{ opacity: 0, duration: 0.1 }}, {t(26) - 0.05});
  tl.fromTo("#chat-claude", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.2, ease: "power3.out" }}, {t(26)});
  // the code strip slides across the drawing
  tl.fromTo("#draw-strip", {{ xPercent: 30, opacity: 0 }}, {{ xPercent: 0, opacity: 1, duration: 0.3, ease: "power3.out" }}, {t(33)});
  // lips: a playhead runs along the waveform
  tl.fromTo("#lips-head", {{ x: 0 }}, {{ x: 700, duration: {round(t(57) - t(51), 2)}, ease: "none" }}, {t(51)});
  // render bar fills, then the tick
  tl.fromTo("#render-fill", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 1.1, ease: "power1.inOut" }}, {t(58)});
  tl.fromTo("#render-done", {{ opacity: 0, y: 8 }}, {{ opacity: 1, y: 0, duration: 0.18 }}, {t(60) + 0.3});
  // stats
  tl.fromTo("#stat-1", {{ opacity: 0, y: 18 }}, {{ opacity: 1, y: 0, duration: 0.22, ease: "back.out(1.8)" }}, {t(62)});
  tl.fromTo("#stat-2", {{ opacity: 0, y: 18 }}, {{ opacity: 1, y: 0, duration: 0.22, ease: "back.out(1.8)" }}, {t(66)});
  // CTA: the keyword types itself into the comment box, then the DM note
  tl.fromTo("#cta-typed", {{ "--n": 0 }}, {{ "--n": 7, duration: 0.5, ease: "steps(7)" }}, {t(69) + 0.15});
  tl.fromTo("#cta-sent", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power3.out" }}, {t(75)});
'''

# ---- Tolu's performance: (time, {part: state})
cues = [
    (0.0, dict(arm="palm", brows="up", eyes="open")),
    (t(9), dict(arm="none", brows="neutral")),
    (t(14), dict(arm="point", brows="raised")),
    (t(16), dict(arm="palm", brows="skeptic")),
    (t(23), dict(arm="none", brows="up", eyes="happy")),
    (t(25), dict(eyes="open")),
    (t(30), dict(arm="point", brows="neutral")),
    (t(36), dict(eyes="side", brows="raised")),
    (t(39), dict(eyes="happy", brows="up")),
    (t(43), dict(arm="palm", eyes="open", brows="raised")),
    (t(51), dict(arm="none", eyes="side", brows="neutral")),
    (t(57), dict(arm="point", eyes="open")),
    (t(62), dict(arm="palm", brows="up")),
    (t(66), dict(eyes="wide", brows="raised")),
    (t(68), dict(eyes="happy")),
    (t(69), dict(arm="point", eyes="open", brows="up")),
    (25.45, dict(arm="none", eyes="happy", mouth="smile")),
]
VARIANTS = dict(arm=["point", "palm"], brows=["neutral", "up", "raised", "worried", "skeptic"],
                eyes=["open", "happy", "wide", "side"], mouth=["talk", "smile"])
cue_js = []
state = dict(arm="none", brows="neutral", eyes="open", mouth="talk")
for time, ch in cues:
    for part, val in ch.items():
        for v in VARIANTS[part]:
            cue_js.append(f'tl.set("#tolu-{part}-{v}", {{ opacity: {1 if v == val else 0} }}, {round(time, 3)});')
        state[part] = val
    if "arm" in ch and ch["arm"] != "none":
        cue_js.append(f'tl.fromTo("#tolu-arm-{ch["arm"]}", {{ rotation: 8, svgOrigin: "-120 250" }}, {{ rotation: 0, svgOrigin: "-120 250", duration: 0.25, ease: "back.out(2)", immediateRender: false }}, {round(time, 3)});')
    cue_js.append(f'tl.fromTo("#tolu-head", {{ y: 0 }}, {{ y: -6, duration: 0.1, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }}, {round(time, 3)});')

# head shakes on "no", "no", "no"
for i in (16, 19, 21):
    cue_js.append(f'tl.to("#tolu-head", {{ rotation: -4, svgOrigin: "0 110", duration: 0.08 }}, {t(i)});')
    cue_js.append(f'tl.to("#tolu-head", {{ rotation: 4, duration: 0.12 }}, {t(i) + 0.08});')
    cue_js.append(f'tl.to("#tolu-head", {{ rotation: 0, duration: 0.1 }}, {t(i) + 0.2});')

blinks = [1.6, 3.9, 6.5, 9.2, 11.0, 13.6, 15.9, 18.2, 20.4, 23.4]

reel = f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; background: #eef2f8;
      background-image: radial-gradient(rgba(31, 47, 87, 0.08) 1.6px, transparent 1.6px); background-size: 34px 34px; }}
    .head {{ position: absolute; left: 120px; width: 768px; top: 290px; height: 230px;
      display: flex; flex-wrap: wrap; align-content: flex-end; column-gap: 0.26em;
      font-family: "Nunito", sans-serif; font-weight: 800; font-size: 70px; line-height: 1.08; color: #10131f; }}
    .head .w {{ display: inline-block; }}
    .head .acc {{ font-family: "EB Garamond", serif; font-style: italic; font-weight: 700; font-size: 80px; color: #2557d6; }}
    .head .strike {{ position: relative; --s: 0; }}
    .head .strike::after {{ content: ""; position: absolute; left: -4px; right: -4px; top: 52%; height: 8px; border-radius: 4px;
      background: #e03131; transform: scaleX(var(--s)); transform-origin: 0 50%; }}

    .cardhost {{ position: absolute; left: 120px; width: 780px; top: 580px; height: 600px; }}
    .card-in {{ position: absolute; inset: 0; opacity: 0; }}
    .card {{ position: absolute; inset: 0; border-radius: 30px; border: 5px solid #1d1d2b; overflow: hidden;
      box-shadow: 0 18px 40px rgba(31, 47, 87, 0.18); }}
    .card.light {{ background: #ffffff; }}
    .card.dark {{ background: #141a2e; color: #e8edf8; }}
    .cap {{ position: absolute; left: 0; right: 0; bottom: 34px; text-align: center; font-family: "Nunito"; font-weight: 800; font-size: 36px; color: #1f2f57; }}

    .tl-ruler {{ display: flex; justify-content: space-between; padding: 40px 50px 10px 190px; font: 700 28px "JetBrains Mono"; color: #7a86a3; }}
    .tl-row {{ display: flex; align-items: center; height: 84px; padding: 0 50px; }}
    .tl-row b {{ width: 140px; font: 800 30px "Nunito"; color: #1f2f57; }}
    .tl-track {{ position: relative; flex: 1; height: 44px; background: #e6ebf4; border-radius: 10px; }}
    .tl-track em {{ position: absolute; top: 10px; width: 24px; height: 24px; background: #2557d6; transform: rotate(45deg); }}
    .xmark {{ position: absolute; inset: 40px; width: calc(100% - 80px); height: calc(100% - 140px); overflow: visible; }}
    .xmark path {{ fill: none; stroke: #e03131; stroke-width: 9; stroke-linecap: round; stroke-dasharray: 140; vector-effect: non-scaling-stroke; }}

    .dots {{ display: flex; align-items: center; gap: 12px; padding: 26px 32px; border-bottom: 3px solid #252d47; }}
    .dots i {{ width: 18px; height: 18px; border-radius: 50%; background: #3a4566; }}
    .dots span {{ margin-left: 14px; font: 700 28px "JetBrains Mono"; color: #8f9bbd; }}
    pre {{ margin: 0; padding: 30px 34px; font: 600 28px/1.55 "JetBrains Mono"; white-space: pre; }}
    pre .k {{ color: #ff8fa3; }} pre .f {{ color: #7cc4ff; }} pre .s {{ color: #b5e48c; }} pre .n {{ color: #ffd166; }} pre .c {{ color: #6c7799; }}

    .card.icon {{ background: #ffffff; }}
    .card.icon svg {{ position: absolute; left: 190px; top: 60px; width: 390px; height: 390px; }}
    .ic {{ fill: none; stroke: #1f2f57; stroke-width: 10; stroke-linejoin: round; stroke-linecap: round; }}
    .ic.fill {{ fill: #2557d6; stroke: none; }}
    .no {{ position: absolute; left: 160px; top: 40px; width: 450px; height: 450px; border-radius: 50%; border: 22px solid #e03131; }}
    .no::after {{ content: ""; position: absolute; left: 50%; top: -10px; bottom: -10px; width: 22px; margin-left: -11px; background: #e03131; transform: rotate(-45deg); }}

    .chat {{ padding: 50px 44px; }}
    .bubble {{ position: absolute; max-width: 560px; padding: 26px 32px; border-radius: 30px; font: 700 36px/1.3 "Nunito"; }}
    .bubble.you {{ right: 44px; top: 70px; background: #2557d6; color: #ffffff; border-bottom-right-radius: 8px; }}
    .bubble.ai {{ left: 44px; top: 300px; background: #eef2f8; color: #10131f; border: 3px solid #d5dcea; border-bottom-left-radius: 8px; }}
    .bubble.ai b {{ display: block; font-size: 28px; color: #5b6785; margin-bottom: 6px; }}
    .bubble.typing {{ display: flex; gap: 12px; padding: 34px; }}
    .bubble.typing i {{ width: 18px; height: 18px; border-radius: 50%; background: #7a86a3; }}

    .card.photo img {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
    .card.photo.sheet {{ background: #eef2f8; }}
    .card.photo.sheet img {{ inset: auto; left: 0; top: -36px; width: 1700px; height: 680px; object-fit: fill; }}
    .card.photo.lips img {{ object-position: 50% 22%; }}
    .strip {{ position: absolute; left: 24px; right: 24px; bottom: 28px; padding: 18px 22px; border-radius: 16px; background: rgba(20, 26, 46, 0.92);
      color: #b5e48c; font: 600 28px "JetBrains Mono"; white-space: nowrap; overflow: hidden; }}

    .voice {{ padding: 44px 46px; }}
    .vlabel {{ font: 800 30px "Nunito"; color: #8f9bbd; }}
    .vname {{ margin-top: 14px; font: 800 46px "Nunito"; color: #ffffff; }}
    .vname span {{ font-size: 30px; color: #8f9bbd; margin-left: 10px; }}
    .wave {{ display: flex; align-items: center; gap: 5px; height: 220px; margin: 22px 0; }}
    .wave i {{ flex: 1; background: #7cc4ff; border-radius: 4px; }}
    .wave.mini {{ position: absolute; left: 30px; right: 30px; bottom: 26px; height: 120px; margin: 0; padding: 0 16px; background: rgba(20, 26, 46, 0.88); border-radius: 18px; }}
    .wave.mini i {{ max-height: 90px; }}
    .wave.mini b {{ position: absolute; left: 16px; top: 10px; bottom: 10px; width: 6px; border-radius: 3px; background: #ffd166; }}

    .term {{ font-family: "JetBrains Mono"; }}
    .tline {{ padding: 26px 40px 0; font-weight: 700; font-size: 32px; color: #e8edf8; }}
    .tline.dim {{ color: #8f9bbd; font-size: 28px; }}
    .tline.ok {{ color: #b5e48c; font-size: 34px; padding-top: 40px; }}
    .bar {{ margin: 40px 40px 0; height: 34px; border-radius: 17px; background: #252d47; overflow: hidden; }}
    .bar b {{ display: block; height: 100%; background: #7cc4ff; transform-origin: 0 50%; }}

    .card.result {{ background: #ffffff; }}
    .phone {{ position: absolute; left: 40px; top: 36px; width: 300px; height: 520px; border-radius: 34px; border: 8px solid #1d1d2b; overflow: hidden; background: #000; }}
    .phone video {{ position: absolute; left: 0; top: 0; width: 100%; height: 100%; object-fit: cover; }}
    .stats {{ position: absolute; left: 380px; right: 30px; top: 60px; bottom: 60px; display: flex; flex-direction: column; justify-content: space-around; }}
    .stat b {{ display: block; font: italic 700 150px/1 "EB Garamond"; color: #2557d6; }}
    .stat b.zero {{ color: #e03131; }}
    .stat span {{ font: 800 36px "Nunito"; color: #1f2f57; }}

    .cta {{ padding: 40px 44px; }}
    .cta-title {{ font: 800 32px "Nunito"; color: #5b6785; padding-bottom: 20px; border-bottom: 3px solid #e6ebf4; }}
    .crow {{ display: flex; align-items: center; gap: 22px; padding: 22px 0; font: 700 32px/1.25 "Nunito"; color: #10131f; }}
    .crow b {{ display: block; font-size: 28px; color: #5b6785; }}
    .av {{ width: 70px; height: 70px; border-radius: 50%; flex: none; }}
    .a1 {{ background: #ffd166; }} .a2 {{ background: #b5e48c; }} .a3 {{ background: #6a3e24; }}
    .cinput {{ flex: 1; height: 80px; border-radius: 40px; border: 4px solid #2557d6; display: flex; align-items: center; padding: 0 30px;
      font: 800 40px "Nunito"; color: #2557d6; letter-spacing: 0.04em; }}
    #cta-typed {{ --n: 0; display: inline-block; overflow: hidden; white-space: nowrap; width: calc(var(--n) * 0.84em); }}
    #cta-caret {{ display: inline-block; width: 4px; height: 44px; background: #2557d6; margin-left: 4px; }}
    .sent {{ position: absolute; left: 44px; right: 44px; bottom: 36px; padding: 22px; border-radius: 20px; background: #1f2f57; color: #ffffff;
      text-align: center; font: 800 34px "Nunito"; opacity: 0; }}

    #tolu-svg {{ position: absolute; left: 470px; top: 1110px; width: 680px; height: 860px; overflow: visible; }}
  </style>
  <div id="root" data-composition-id="reel" data-width="1080" data-height="1920">
    {"".join(card_html)}
    {"".join(head_html)}
    <svg id="tolu-svg" data-layout-ignore viewBox="-340 -300 680 860"><g id="tolu-place" transform="scale(1.25)"></g></svg>
  </div>
  <script>
    {TOLU}
    document.getElementById("tolu-place").innerHTML = toluRig("tolu");
    const MOUTH = {json.dumps(MOUTH, separators=(",", ":"))};
    const tl = gsap.timeline({{ paused: true }});

    function word(sel, at, dur) {{
      tl.fromTo(sel, {{ opacity: 0.18, y: 10 }}, {{ opacity: 1, y: 0, duration: dur, ease: "power3.out" }}, at);
    }}
    function cardIn(sel, s, e) {{
      if (s === 0) tl.set(sel, {{ opacity: 1 }}, 0);
      else tl.fromTo(sel, {{ opacity: 0, y: 26, scale: 0.96 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.24, ease: "power3.out" }}, s);
      tl.to(sel, {{ scale: 1.02, duration: Math.max(0.1, e - s - 0.4), ease: "none" }}, s + 0.24);
      tl.to(sel, {{ opacity: 0, duration: 0.1, ease: "power2.in" }}, e - 0.1);
    }}

    // first frame already shows the hook: words before the first word start are dimmed, not hidden
    {" ".join(head_js)}
    {" ".join(card_js)}
    {beats}

    // presenter
    tl.set("#tolu-mouth-talk", {{ svgOrigin: "0 62", scaleY: 0.14 }}, 0);
    MOUTH.forEach((m, i) => tl.set("#tolu-mouth-talk", {{ scaleY: 0.14 + 0.86 * m }}, {VO_START} + i / 30));
    tl.set("#tolu-mouth-talk", {{ scaleY: 0.14 }}, {VO_START} + MOUTH.length / 30);
    {" ".join(cue_js)}
    {" ".join(f'tl.to("#tolu-eyes-open", {{ scaleY: 0.1, svgOrigin: "0 -12", duration: 0.06 }}, {b}); tl.to("#tolu-eyes-open", {{ scaleY: 1, duration: 0.08 }}, {b + 0.06});' for b in blinks)}
    tl.fromTo("#tolu-svg", {{ y: 0 }}, {{ y: -8, duration: 1.2, ease: "sine.inOut", yoyo: true, repeat: 21 }}, 0);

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
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #eef2f8; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
      <div id="reel" data-composition-id="reel" data-composition-src="compositions/reel.html" data-start="0" data-duration="{END}"
        data-track-index="0" data-track-kind="graphics" data-width="1080" data-height="1920"></div>
      <audio id="vo" class="clip" src="assets/vo.wav" data-start="{VO_START}" data-duration="25.56" data-track-index="1" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
'''
open("index.html", "w").write(index)
print("built", len(groups), "headline groups,", len(cards), "cards")
