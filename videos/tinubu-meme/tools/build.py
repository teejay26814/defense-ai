"""Build the 'Tinubu' market meme: compositions/scene.html + index.html.

Run from the project folder: python3 tools/build.py
Inputs: assets/voice.wav (the scream take), assets/mouth.json (per-frame loudness), assets/tolu.js (rig).
"""
import json

MOUTH = json.load(open("assets/mouth.json"))
STEPS = json.load(open("assets/steps.json"))
TOLU = open("assets/tolu.js").read()
V = 1.6                      # the hum starts here (while he walks)
WALK_A_END, WALK_END = 1.4, 4.5   # feet shot, then the walk
RICE = 5.5                   # the rice and its tag, on their own
RISE = 7.6                   # the price starts climbing
RISE_T = [0.0, 0.42, 0.78, 1.08, 1.33, 1.54, 1.72, 1.88]
RISE_V = [28000, 31500, 36000, 42500, 51000, 63500, 78000, 98500]
RISE_END = RISE + RISE_T[-1]
FACE = 10.0                  # cut to his face
S = FACE + 0.8 - 1.0         # take C starts so "Ehn?!" lands 0.8 s after the cut
# beats from the waveform (seconds into the take)
# beats inside take C, from its waveform
GASP = S + 1.0                                   # "Ehn?!"
HAA = S + 2.15                                   # "Haa!"
T1, T1_BU, T1_END = S + 2.85, S + 3.2, S + 4.25  # Tinubu 1
T2, T2_BU, T2_END = S + 4.7, S + 5.35, S + 6.55  # Tinubu 2
EGBA, EGBA_END = S + 7.0, S + 8.25               # "E gba mi o!"
T3, T3_BU, T3_END = S + 8.6, S + 9.3, S + 11.0   # Tinubu 3, the long one
TEAR = T3_END + 0.55
CARD = TEAR + 1.7
END = round(CARD + 2.7, 2)

HX, HY, HS = 330, 820, 1.6   # Tolu's head in world coordinates and scale


def stripes():
    out = []
    cols = ["#2557d6", "#f5f7fb"]
    for i, x in enumerate(range(-600, 1700, 90)):
        out.append(f'<rect x="{x}" y="-500" width="90" height="740" fill="{cols[i % 2]}" />')
        out.append(f'<circle cx="{x + 45}" cy="240" r="45" fill="{cols[i % 2]}" />')
    return "".join(out)


def umbrellas():
    data = [(-60, "#e03131"), (150, "#ffd166"), (360, "#2b9348"), (600, "#2557d6"), (820, "#e8590c"), (1040, "#ffd166"), (1240, "#e03131")]
    out = []
    for x, c in data:
        out.append(f'<path d="M{x - 120} 640 Q{x} 520 {x + 120} 640 Z" fill="{c}" stroke="#1d1d2b" stroke-width="5" />')
        out.append(f'<path d="M{x} 640 L{x} 760" stroke="#1d1d2b" stroke-width="6" />')
    return "".join(out)


def tomatoes(cx, cy, n=9):
    out = []
    pts = [(-60, 0), (-20, -6), (20, -4), (60, 2), (-40, -38), (0, -42), (40, -36), (-18, -74), (22, -70)][:n]
    for dx, dy in pts:
        out.append(f'<circle cx="{cx + dx}" cy="{cy + dy}" r="26" fill="#e03131" stroke="#1d1d2b" stroke-width="4" />')
        out.append(f'<path d="M{cx + dx - 8} {cy + dy - 24} L{cx + dx} {cy + dy - 18} L{cx + dx + 8} {cy + dy - 24}" stroke="#2b9348" stroke-width="5" fill="none" stroke-linecap="round" />')
    return "".join(out)


def peppers(cx, cy):
    out = []
    for i, (dx, dy, c) in enumerate([(-50, 0, "#e8590c"), (-14, -10, "#e03131"), (22, -2, "#ffd166"), (56, 4, "#e03131"), (-30, -34, "#e03131"), (10, -40, "#e8590c"), (44, -30, "#e03131")]):
        out.append(f'<ellipse cx="{cx + dx}" cy="{cy + dy}" rx="17" ry="24" fill="{c}" stroke="#1d1d2b" stroke-width="4" transform="rotate({(i * 23) % 50 - 25} {cx + dx} {cy + dy})" />')
    return "".join(out)


def basket(cx, top, w=260):
    return (f'<path d="M{cx - w / 2} {top} L{cx + w / 2} {top} L{cx + w / 2 - 30} {top + 110} L{cx - w / 2 + 30} {top + 110} Z" fill="#c98b4a" stroke="#1d1d2b" stroke-width="5" />'
            f'<path d="M{cx - w / 2 + 12} {top + 36} L{cx + w / 2 - 12} {top + 36} M{cx - w / 2 + 22} {top + 72} L{cx + w / 2 - 22} {top + 72}" stroke="#a86f36" stroke-width="5" />')


WORLD = f'''
<svg id="world" data-layout-ignore width="1080" height="1920" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg">
  <rect x="-900" y="-600" width="2900" height="1400" fill="#9fd0f5" />
  <g fill="#cbb594" stroke="#1d1d2b" stroke-width="5">
    <rect x="-300" y="380" width="260" height="300" /><rect x="-20" y="330" width="220" height="350" />
    <rect x="760" y="360" width="240" height="320" /><rect x="1010" y="300" width="300" height="380" />
  </g>
  <g fill="#7fa6c9">
    <rect x="0" y="380" width="40" height="50" /><rect x="90" y="380" width="40" height="50" /><rect x="0" y="470" width="40" height="50" /><rect x="90" y="470" width="40" height="50" />
    <rect x="800" y="410" width="40" height="50" /><rect x="900" y="410" width="40" height="50" /><rect x="800" y="500" width="40" height="50" /><rect x="900" y="500" width="40" height="50" />
  </g>
  <rect x="-900" y="700" width="2900" height="600" fill="#c8a77d" />
  {umbrellas()}
  <g id="crowd" fill="#4a3426" opacity="0.35">
    <circle cx="80" cy="760" r="26" /><rect x="54" y="784" width="52" height="90" rx="22" />
    <circle cx="980" cy="770" r="24" /><rect x="956" y="792" width="48" height="84" rx="20" />
  </g>
  <!-- shelf behind Tolu -->
  <rect x="-200" y="1080" width="1500" height="30" fill="#7a4a2a" stroke="#1d1d2b" stroke-width="5" />
  {basket(150, 980)}{tomatoes(150, 990, 7)}
  {basket(930, 980)}{peppers(930, 990)}
  <!-- poles -->
  <rect x="20" y="180" width="34" height="1200" fill="#7a4a2a" stroke="#1d1d2b" stroke-width="5" />
  <rect x="1026" y="180" width="34" height="1200" fill="#7a4a2a" stroke="#1d1d2b" stroke-width="5" />
  <!-- canopy -->
  <g>{stripes()}</g>
  <rect x="-900" y="-600" width="2900" height="40" fill="#1d1d2b" opacity="0.08" />

  <!-- Tolu -->
  <g transform="translate({HX} {HY}) scale({HS})"><g id="tolu-slide"><g id="tolu-place"></g></g></g>

  <!-- counter -->
  <rect x="-300" y="1236" width="1700" height="56" rx="6" fill="#a56d43" stroke="#1d1d2b" stroke-width="6" />
  <rect x="-300" y="1290" width="1700" height="1100" fill="#8a5a36" stroke="#1d1d2b" stroke-width="6" />
  <path d="M-300 1420 L1400 1420 M-300 1560 L1400 1560 M-300 1700 L1400 1700" stroke="#764a2b" stroke-width="6" />

  <!-- the rice sack and its price tag -->
  <g id="sack-pos" transform="translate(60 0)"><g id="sack">
    <path d="M640 1250 Q610 1080 650 960 Q700 930 760 948 Q800 930 850 948 Q910 930 960 960 Q1000 1080 980 1250 Z"
      fill="#f2efe6" stroke="#1d1d2b" stroke-width="6" stroke-linejoin="round" />
    <path d="M700 940 Q780 900 860 920 L850 950 Q780 930 712 960 Z" fill="#e2dccb" stroke="#1d1d2b" stroke-width="5" />
    <path d="M650 1000 L975 1000 M645 1060 L982 1060 M642 1130 L985 1130 M642 1200 L984 1200" stroke="#ddd6c4" stroke-width="4" />
    <rect x="672" y="984" width="280" height="64" rx="8" fill="#e03131" stroke="#1d1d2b" stroke-width="4" />
    <text x="812" y="1028" text-anchor="middle" font-family="Archivo Black" font-size="32" fill="#ffffff">RICE 50KG</text>
    <g id="tag" transform="translate(0 -30) rotate(-5 812 1150)">
      <rect x="682" y="1086" width="260" height="128" rx="10" fill="#ffffff" stroke="#1d1d2b" stroke-width="5" />
      <circle cx="702" cy="1108" r="7" fill="#1d1d2b" />
      <text id="price" x="812" y="1176" text-anchor="middle" font-family="Archivo Black" font-size="56" fill="#10131f">N28,000</text>
      <path id="price-strike" d="M700 1150 L924 1150" stroke="#e03131" stroke-width="12" stroke-linecap="round" stroke-dasharray="230" stroke-dashoffset="230" />
    </g>
    <g id="newtag" opacity="0">
      <g transform="rotate(7 830 1236)">
        <rect x="694" y="1184" width="272" height="104" rx="10" fill="#ffd166" stroke="#1d1d2b" stroke-width="5" />
        <text x="830" y="1258" text-anchor="middle" font-family="Archivo Black" font-size="58" fill="#e03131">N98,500</text>
      </g>
    </g>
  </g></g>
</svg>'''


def walk_layers():
    road = "".join(f'<rect x="{x}" y="0" width="14" height="70" rx="6" fill="#b08a5e" />' for x in [-200])
    dashes = "".join(f'<rect x="530" y="{y}" width="20" height="90" rx="8" fill="#e9dcc2" />' for y in range(-400, 2200, 260))
    pebbles = "".join(f'<circle cx="{(i * 397) % 1080}" cy="{(i * 263) % 2400 - 400}" r="{6 + (i * 7) % 9}" fill="#a8835a" />' for i in range(40))
    legs = """
      <g id="foot-l"><rect x="300" y="-200" width="150" height="1200" rx="40" fill="#24304f" stroke="#1d1d2b" stroke-width="8" />
        <path d="M250 990 Q250 900 380 900 Q520 900 520 990 Q520 1060 380 1060 Q250 1060 250 990 Z" fill="#f5f7fb" stroke="#1d1d2b" stroke-width="8" />
        <path d="M270 1010 L500 1010" stroke="#2557d6" stroke-width="14" stroke-linecap="round" /></g>
      <g id="foot-r"><rect x="630" y="-200" width="150" height="1200" rx="40" fill="#24304f" stroke="#1d1d2b" stroke-width="8" />
        <path d="M560 990 Q560 900 700 900 Q830 900 830 990 Q830 1060 700 1060 Q560 1060 560 990 Z" fill="#f5f7fb" stroke="#1d1d2b" stroke-width="8" />
        <path d="M580 1010 L810 1010" stroke="#2557d6" stroke-width="14" stroke-linecap="round" /></g>"""
    feet = f"""<div id="walk-a" class="clip layer" data-start="0" data-duration="{WALK_A_END}">
      <svg data-layout-ignore width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0;overflow:hidden">
        <rect x="0" y="0" width="1080" height="1920" fill="#c8a77d" />
        <g id="road-a">{pebbles}{dashes}</g>
        <g transform="translate(0 480)">{legs}</g>
      </svg></div>"""
    stalls = "".join(
        f'<g transform="translate({x} 0)"><path d="M-130 760 Q0 640 130 760 Z" fill="{c}" stroke="#1d1d2b" stroke-width="6" /><path d="M0 760 L0 900" stroke="#1d1d2b" stroke-width="7" />'
        f'<rect x="-110" y="900" width="220" height="120" fill="#a56d43" stroke="#1d1d2b" stroke-width="6" /></g>'
        for x, c in [(-40, "#e03131"), (230, "#ffd166"), (850, "#2b9348"), (1120, "#2557d6")])
    walkb = f"""<div id="walk-b" class="clip layer" data-start="{WALK_A_END}" data-duration="{round(WALK_END - WALK_A_END, 2)}">
      <svg data-layout-ignore width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0;overflow:hidden">
        <rect x="0" y="0" width="1080" height="1920" fill="#9fd0f5" />
        <g id="street-bg">
          <g fill="#cbb594" stroke="#1d1d2b" stroke-width="5"><rect x="-100" y="380" width="300" height="420" /><rect x="880" y="340" width="320" height="460" /><rect x="360" y="470" width="360" height="330" /></g>
          <g fill="#7fa6c9"><rect x="-40" y="440" width="50" height="60" /><rect x="70" y="440" width="50" height="60" /><rect x="940" y="400" width="50" height="60" /><rect x="1050" y="400" width="50" height="60" /><rect x="420" y="520" width="50" height="60" /><rect x="600" y="520" width="50" height="60" /></g>
          <rect x="-200" y="800" width="1500" height="1300" fill="#c8a77d" />
          <path d="M420 800 L-200 1920 L1280 1920 L660 800 Z" fill="#b99467" />
          {stalls}
          <g fill="#4a3426" opacity="0.4"><circle cx="440" cy="830" r="20" /><rect x="420" y="848" width="40" height="70" rx="16" /><circle cx="680" cy="840" r="18" /><rect x="662" y="856" width="36" height="64" rx="14" /></g>
        </g>
        <g transform="translate(540 1250) scale(2)"><g id="walker-bob"><g id="walker-place"></g></g></g>
        <g id="bubble" opacity="0">
          <circle cx="600" cy="905" r="16" fill="#ffffff" stroke="#1d1d2b" stroke-width="5" />
          <circle cx="650" cy="860" r="24" fill="#ffffff" stroke="#1d1d2b" stroke-width="5" />
          <rect x="590" y="640" width="380" height="190" rx="95" fill="#ffffff" stroke="#1d1d2b" stroke-width="6" />
          <text x="780" y="718" text-anchor="middle" font-family="Nunito" font-weight="800" font-size="40" fill="#5b6785">Budget:</text>
          <text x="780" y="790" text-anchor="middle" font-family="Archivo Black" font-size="62" fill="#2b9348">N28,000</text>
        </g>
      </svg></div>"""
    return feet + walkb

scene = f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; background: #9fd0f5; }}
    #cam {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }}
    #world {{ position: absolute; left: 0; top: 0; overflow: visible; }}
    .layer {{ position: absolute; inset: 0; overflow: hidden; }}
    #flash {{ position: absolute; inset: 0; background: #e03131; opacity: 0; pointer-events: none; }}
    .big {{ position: absolute; left: 120px; right: 192px; top: 300px; height: 260px; display: flex; align-items: center; justify-content: center; text-align: center; overflow: visible; }}
    .big span {{ display: inline-block; font-family: "Archivo Black", sans-serif; color: #ffffff; line-height: 1;
      -webkit-text-stroke: 18px #10131f; paint-order: stroke fill; text-shadow: 0 10px 0 rgba(16, 19, 31, 0.5); }}
    .big.low {{ top: 1000px; height: 200px; }}
    #hook span {{ font-size: 64px; -webkit-text-stroke: 14px #10131f; }}
    #say-budget span {{ font-size: 76px; color: #b5e48c; }}
    #say-wait span {{ font-size: 96px; color: #ffffff; }}
    #say-ehn span {{ font-size: 120px; color: #ffd166; }}
    #say-haa span {{ font-size: 130px; color: #ffffff; }}
    #say-egba span {{ font-size: 100px; color: #ffd166; }}
    #say-egba small {{ display: block; margin-top: 14px; font-family: "Nunito", sans-serif; font-weight: 800; font-size: 40px; color: #ffffff; -webkit-text-stroke: 10px #10131f; paint-order: stroke fill; }}
    #say-1 span {{ font-size: 108px; }}
    #say-2 span {{ font-size: 104px; color: #ffd166; }}
    #say-3 span {{ font-size: 88px; color: #ff6b6b; }}
    #say-hum span {{ font-size: 60px; -webkit-text-stroke: 12px #10131f; }}
    #endcard {{ position: absolute; inset: 0; }}
    #end-bg {{ position: absolute; inset: 0; background: #2b9348; opacity: 0; }}
    #end-text {{ position: absolute; left: 130px; right: 200px; top: 600px; height: 560px; display: flex; flex-direction: column; justify-content: center; text-align: center; }}
    #end-line {{ font-family: "Archivo Black", sans-serif; font-size: 150px; line-height: 1.0; color: #ffffff; -webkit-text-stroke: 16px #10131f; paint-order: stroke fill; }}
    #end-line em {{ font-style: normal; color: #ffd166; }}
  </style>
  <div id="root" data-composition-id="scene" data-width="1080" data-height="1920">
    <div id="cam">{WORLD}</div>
    {walk_layers()}
    <div id="flash"></div>
    <!-- Manim cutaway: the price line jumps with each tick (manim/price_chart.py) -->
    <video id="chart" class="clip" src="assets/price_chart.mp4" muted playsinline data-start="{round(RISE + 0.35, 3)}" data-duration="1.37"
      style="position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover;"></video>
    <!-- Tolu watches the chart from below: eyes follow the line up, brows knot, sweat, mouth drops -->
    <div id="watcher" class="clip" data-start="{round(RISE + 0.35, 3)}" data-duration="1.37" style="position: absolute; inset: 0;">
      <svg data-layout-ignore width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0;overflow:visible">
        <g transform="translate(770 1600) scale(1.8)"><g id="rx-bob"><g id="rx-place"></g>
          <path id="rx-sweat" d="M100 -70 Q114 -46 100 -36 Q86 -46 100 -70 Z" fill="#8fd3ff" stroke="#1d1d2b" stroke-width="4" opacity="0" />
        </g></g>
      </svg>
    </div>

    <div id="hook" class="clip big" data-start="0" data-duration="2.6"><span>POV: you have N28,000 for rice</span></div>
    <div id="say-budget" class="clip big" data-start="{RICE + 0.3}" data-duration="1.8"><span>Exactly my budget!</span></div>
    <div id="say-wait" class="clip big" data-start="{RISE + 0.5}" data-duration="{round(RISE_END - RISE - 0.5, 2)}"><span>Wait...</span></div>
    <div id="say-hum" class="clip big low" data-start="{V + 0.1}" data-duration="1.6"><span>mm-hmm-mm</span></div>
    <div id="say-ehn" class="clip big" data-start="{GASP}" data-duration="{round(HAA - GASP, 2)}"><span>EHN?!</span></div>
    <div id="say-haa" class="clip big" data-start="{HAA}" data-duration="{round(T1 - HAA, 2)}"><span>HÁÀ!</span></div>
    <div id="say-1" class="clip big" data-start="{T1}" data-duration="{round(T2 - T1, 2)}"><span>TINÚBÚ!</span></div>
    <div id="say-2" class="clip big" data-start="{T2}" data-duration="{round(EGBA - T2, 2)}"><span>TINÚBÚÚÚ!!</span></div>
    <div id="say-egba" class="clip big" data-start="{EGBA}" data-duration="{round(T3 - EGBA, 2)}"><span>E GBÀ MÍ O!<small>(somebody help me!)</small></span></div>
    <div id="say-3" class="clip big" data-start="{T3}" data-duration="{round(T3_END + 0.3 - T3, 2)}" data-layout-allow-overflow><span>TINÚBÚÚÚÚ!!!</span></div>

    <div id="endcard" class="clip" data-start="{CARD}" data-duration="{round(END - CARD, 2)}">
      <div id="end-bg"></div>
      <div id="end-text"><div id="end-line">GET YOUR <em>PVC!!!</em></div></div>
    </div>
  </div>
  <script>
    {TOLU}
    document.getElementById("tolu-place").innerHTML = toluRig("tolu");
    document.getElementById("rx-place").innerHTML = toluRig("rx");
    const MOUTH = {json.dumps(MOUTH, separators=(",", ":"))};
    const STEPS = {json.dumps(STEPS)};
    const tl = gsap.timeline({{ paused: true }});

    // ---- camera: centre world point (px,py) on screen (540,sy) at scale s
    function shot(t, px, py, s, sy = 900) {{ tl.set("#cam", {{ x: 540 - px * s, y: sy - py * s, scale: s, transformOrigin: "0 0" }}, t); }}
    function push(t, d, px, py, s, sy = 900) {{ tl.to("#cam", {{ x: 540 - px * s, y: sy - py * s, scale: s, duration: d, ease: "sine.inOut" }}, t); }}
    shot(0, 540, 1010, 1.0, 960);
    shot({WALK_END}, 540, 1010, 1.0, 960); push({WALK_END}, {round(RICE - WALK_END, 2)}, 540, 1010, 1.05, 960); // he arrives at the stall
    shot({RICE}, 872, 1170, 2.0, 960); push({RICE}, {round(FACE - RICE, 2)}, 872, 1170, 2.3, 960);              // the rice and its tag
    tl.fromTo("#world", {{ y: 0 }}, {{ y: -18, duration: 0.08, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }}, {RISE_END});
    shot({FACE}, {HX}, {HY}, 1.75, 860); push({FACE}, {round(T1 - FACE, 2)}, {HX}, {HY}, 1.95, 860);     // his face
    shot({T1}, {HX}, {HY + 60}, 1.35, 980); push({T1}, {round(T2 - T1, 2)}, {HX}, {HY + 60}, 1.5, 980);  // Tinubu 1
    shot({T2}, {HX}, {HY + 30}, 1.9, 940);  push({T2}, {round(EGBA - T2, 2)}, {HX}, {HY + 30}, 2.05, 940); // Tinubu 2
    shot({EGBA}, {HX}, {HY + 80}, 1.45, 1000); push({EGBA}, {round(T3 - EGBA, 2)}, {HX}, {HY + 80}, 1.55, 1000); // help me o
    shot({T3}, {HX}, {HY + 10}, 2.3, 900);  push({T3}, {round(T3_END - T3, 2)}, {HX}, {HY + 10}, 2.9, 900); // Tinubu 3
    shot({T3_END + 0.3}, {HX - 62 * HS}, {HY}, 3.6, 860);                                                  // the tear
    push({T3_END + 0.3}, {round(CARD - T3_END - 0.3, 2)}, {HX - 62 * HS}, {HY}, 3.8, 860);

    // ---- deterministic shake, strongest on the last scream
    let seed = 3;
    const rnd = () => ((seed = (seed * 16807) % 2147483647) / 2147483647) - 0.5;
    function shake(a, b, amp) {{
      for (let t = a; t < b - 0.06; t += 0.05) tl.to("#world", {{ x: rnd() * amp, y: rnd() * amp, rotation: rnd() * amp * 0.06, duration: 0.05, ease: "none" }}, t);
      tl.to("#world", {{ x: 0, y: 0, rotation: 0, duration: 0.05 }}, b - 0.05);
    }}
    shake({T1}, {T1_END}, 14); shake({T2}, {T2_END}, 20); shake({T3}, {T3_END}, 28);
    [{T1_BU}, {T2_BU}, {T3_BU}].forEach((t, i) => {{
      tl.fromTo("#flash", {{ opacity: 0 }}, {{ opacity: 0.18 + i * 0.06, duration: 0.06, immediateRender: false }}, t);
      tl.to("#flash", {{ opacity: 0, duration: 0.35, ease: "power2.out" }}, t + 0.06);
    }});

    // ---- the price: exactly his budget... then it climbs, one tick at a time
    const RT = {RISE_T}, RV = {RISE_V};
    const clock = {{ t: 0 }};
    tl.fromTo(clock, {{ t: 0 }}, {{ t: RT[RT.length - 1], duration: RT[RT.length - 1], ease: "none", onUpdate: () => {{
      let k = 0; while (k + 1 < RT.length && clock.t >= RT[k + 1]) k++;
      const el = document.getElementById("price");
      el.textContent = "N" + RV[k].toLocaleString("en-US");
      el.setAttribute("fill", k === RT.length - 1 ? "#e03131" : "#10131f");
    }} }}, {RISE});
    RT.slice(1).forEach((t, k) => tl.fromTo("#tag", {{ y: 0 }}, {{ y: -10 - k * 2, duration: 0.05, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }}, {RISE} + t));
    tl.fromTo("#tag", {{ scale: 1 }}, {{ scale: 1.15, svgOrigin: "812 1150", duration: 0.1, yoyo: true, repeat: 1, immediateRender: false }}, {RISE_END});

    // ---- Tolu watching the chart
    const C0 = {round(RISE + 0.35, 3)}, C1 = {round(RISE + 0.35 + 1.37, 3)};
    tl.set(["#rx-mouth-talk", "#rx-eyes-open", "#rx-brows-neutral"], {{ opacity: 0 }}, 0);
    tl.set(["#rx-mouth-flat", "#rx-eyes-wide", "#rx-brows-up"], {{ opacity: 1 }}, 0);
    tl.fromTo("#rx-bob", {{ y: 160 }}, {{ y: 0, duration: 0.22, ease: "power3.out" }}, C0);
    tl.fromTo("#rx-eyes-wide circle", {{ x: -4, y: -2 }}, {{ x: -7, y: -9, duration: C1 - C0 - 0.1, ease: "power1.in" }}, C0);
    tl.set("#rx-brows-up", {{ opacity: 0 }}, C0 + 0.55); tl.set("#rx-brows-worried", {{ opacity: 1 }}, C0 + 0.55);
    tl.fromTo("#rx-sweat", {{ opacity: 0, y: 0 }}, {{ opacity: 1, y: 0, duration: 0.1 }}, C0 + 0.6);
    tl.to("#rx-sweat", {{ y: 60, duration: 0.7, ease: "power1.in" }}, C0 + 0.7);
    tl.set("#rx-mouth-flat", {{ opacity: 0 }}, C1 - 0.3); tl.set("#rx-mouth-o", {{ opacity: 1 }}, C1 - 0.3);
    tl.fromTo("#rx-head", {{ y: 0 }}, {{ y: -14, duration: 0.1, yoyo: true, repeat: 1, immediateRender: false }}, C1 - 0.3);

    // ---- the walk: feet first, then Tolu walking toward us, humming
    tl.fromTo("#road-a", {{ y: 0 }}, {{ y: 520, duration: {WALK_A_END}, ease: "none" }}, 0);
    [0.25, 0.71, 1.17].forEach((t, i) => {{
      const f = i % 2 ? "#foot-r" : "#foot-l";
      tl.fromTo(f, {{ y: 0, scale: 1 }}, {{ y: -60, scale: 1.06, transformOrigin: "50% 100%", duration: 0.2, ease: "power2.out", immediateRender: false }}, t - 0.2);
      tl.to(f, {{ y: 0, scale: 1, duration: 0.12, ease: "power2.in" }}, t);
    }});
    document.getElementById("walker-place").innerHTML = toluRig("walker");
    ["mouth-talk", "eyes-open", "brows-neutral"].forEach((k) => tl.set("#walker-" + k, {{ opacity: 0 }}, 0));
    ["mouth-smile", "eyes-happy", "brows-up"].forEach((k) => tl.set("#walker-" + k, {{ opacity: 1 }}, 0));
    tl.fromTo("#street-bg", {{ scale: 1 }}, {{ scale: 1.14, transformOrigin: "50% 45%", duration: {round(WALK_END - WALK_A_END, 2)}, ease: "none" }}, {WALK_A_END});
    STEPS.filter((t) => t > {WALK_A_END} && t < {WALK_END}).forEach((t, i) => {{
      tl.fromTo("#walker-bob", {{ y: 0 }}, {{ y: 8, duration: 0.12, yoyo: true, repeat: 1, ease: "sine.inOut", immediateRender: false }}, t - 0.06);
      tl.to("#walker-head", {{ rotation: i % 2 ? -3 : 3, transformOrigin: "50% 100%", duration: 0.4, ease: "sine.inOut" }}, t - 0.06);
    }});
    tl.fromTo("#bubble", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, transformOrigin: "30% 100%", duration: 0.25, ease: "back.out(2)" }}, 2.4);

    // ---- he walks into the stall shot and stops at the counter
    tl.fromTo("#tolu-slide", {{ x: -350 }}, {{ x: 0, duration: 0.85, ease: "power2.out", immediateRender: false }}, {WALK_END});
    STEPS.filter((t) => t > {WALK_END}).forEach((t) => tl.fromTo("#tolu-head", {{ y: 0 }}, {{ y: 10, duration: 0.1, yoyo: true, repeat: 1, immediateRender: false }}, t - 0.05));

    // ---- base states
    tl.set("#tolu-mouth-talk", {{ opacity: 0 }}, 0);
    tl.set("#tolu-mouth-smile", {{ opacity: 1 }}, 0);
    tl.set("#tolu-brows-neutral", {{ opacity: 0 }}, 0);
    tl.set("#tolu-brows-up", {{ opacity: 1 }}, 0);
    tl.set("#tolu-eyes-open", {{ opacity: 0 }}, 0);
    tl.set("#tolu-eyes-happy", {{ opacity: 1 }}, 0);

    function swap(part, from, to, t) {{
      tl.set(`#tolu-${{part}}-${{from}}`, {{ opacity: 0 }}, t);
      tl.set(`#tolu-${{part}}-${{to}}`, {{ opacity: 1 }}, t);
    }}
    // humming: happy head bob


    // he sees the price: smile drops, eyes go wide, brows knot, eyes well up
    swap("eyes", "happy", "wide", {FACE}); swap("mouth", "smile", "flat", {FACE}); swap("brows", "up", "neutral", {FACE});
    tl.to("#tolu-eyes-wide", {{ scaleY: 0.1, transformOrigin: "50% 50%", duration: 0.06 }}, {FACE + 0.25}); tl.to("#tolu-eyes-wide", {{ scaleY: 1, duration: 0.08 }}, {FACE + 0.31});
    swap("mouth", "flat", "o", {GASP}); swap("brows", "neutral", "worried", {GASP});
    tl.fromTo("#tolu-head", {{ y: 0 }}, {{ y: -16, duration: 0.1, yoyo: true, repeat: 1, immediateRender: false }}, {HAA});
    tl.fromTo("#tolu-head", {{ y: 0 }}, {{ y: -14, duration: 0.1, yoyo: true, repeat: 1, immediateRender: false }}, {GASP});
    tl.fromTo("#tolu-wet", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, immediateRender: false }}, {GASP + 0.25});

    // the screams: mouth wide, eyes screwed shut, head thrown back, arm up
    swap("mouth", "o", "scream", {T1}); swap("eyes", "wide", "squeeze", {T1});
    tl.set("#tolu-arm-palm", {{ opacity: 1 }}, {T1});
    tl.fromTo("#tolu-arm-palm", {{ rotation: 20 }}, {{ rotation: 0, transformOrigin: "100% 100%", duration: 0.2, ease: "back.out(2)", immediateRender: false }}, {T1});
    [[{T1}, {T1_END}], [{T2}, {T2_END}], [{T3}, {T3_END}]].forEach(([a, b], i) => {{
      tl.to("#tolu-head", {{ rotation: -6 - i * 2, y: -10 - i * 4, transformOrigin: "50% 100%", duration: 0.18, ease: "power2.out" }}, a);
      tl.to("#tolu-head", {{ rotation: 0, y: 0, duration: 0.25, ease: "power2.inOut" }}, b);
    }});
    swap("eyes", "squeeze", "wide", {T1_END}); swap("eyes", "wide", "squeeze", {T2});
    swap("eyes", "squeeze", "wide", {T2_END}); swap("eyes", "wide", "squeeze", {T3});
    tl.fromTo("#tolu-head", {{ rotation: 0 }}, {{ rotation: 5, transformOrigin: "50% 100%", duration: 0.2, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }}, {EGBA});
    tl.set("#tolu-arm-palm", {{ opacity: 0 }}, {EGBA}); tl.set(["#tolu-arm-head", "#tolu-hoh"], {{ opacity: 1 }}, {EGBA});
    tl.set(["#tolu-arm-head", "#tolu-hoh"], {{ opacity: 0 }}, {T3}); tl.set("#tolu-arm-palm", {{ opacity: 1 }}, {T3});
    tl.set("#tolu-mouth-scream", {{ transformOrigin: "50% 0%" }}, 0);
    MOUTH.forEach((m, i) => {{
      const t = {S} + i / 30;
      if (t >= {T1} && t < {T3_END}) tl.set("#tolu-mouth-scream", {{ scaleY: 0.35 + 0.75 * m, scaleX: 0.9 + 0.15 * m }}, t);
    }});

    // after: drained, mouth falls to an "o", the tear peeks out... and goes back in
    swap("mouth", "scream", "o", {T3_END}); swap("eyes", "squeeze", "wide", {T3_END});
    tl.set("#tolu-arm-palm", {{ opacity: 0 }}, {T3_END});
    tl.set("#tolu-tear", {{ opacity: 1, y: -18, scale: 0.6, transformOrigin: "50% 0%" }}, {TEAR});
    tl.to("#tolu-tear", {{ y: 4, scale: 1, duration: 0.45, ease: "power2.out" }}, {TEAR});
    tl.to("#tolu-tear", {{ x: -2, duration: 0.12, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {TEAR + 0.5});
    tl.to("#tolu-tear", {{ y: -18, scale: 0.6, duration: 0.35, ease: "power2.in" }}, {TEAR + 1.05});
    tl.set("#tolu-tear", {{ opacity: 0 }}, {TEAR + 1.4});

    // ---- words
    function pop(sel, t, s = 0.55) {{ tl.fromTo(sel, {{ scale: s, opacity: 0, rotation: -4 }}, {{ scale: 1, opacity: 1, rotation: 0, duration: 0.16, ease: "back.out(2.6)" }}, t); }}
    pop("#say-hum span", {V + 0.1}, 0.8); pop("#say-ehn span", {GASP}); pop("#say-haa span", {HAA}); pop("#say-egba span", {EGBA}); pop("#say-1 span", {T1}); pop("#say-2 span", {T2}); pop("#say-3 span", {T3});
    tl.to("#say-3 span", {{ scale: 1.1, duration: {round(T3_END - T3_BU, 2)}, ease: "power1.in" }}, {T3_BU});
    tl.to("#say-1 span", {{ scale: 1.06, duration: {round(T1_END - T1_BU, 2)}, ease: "power1.in" }}, {T1_BU});
    tl.to("#say-2 span", {{ scale: 1.06, duration: {round(T2_END - T2_BU, 2)}, ease: "power1.in" }}, {T2_BU});

    // ---- end card
    tl.fromTo("#end-bg", {{ opacity: 0 }}, {{ opacity: 0.94, duration: 0.2 }}, {CARD});
    tl.fromTo("#end-line", {{ opacity: 0, scale: 0.5, rotation: -6 }}, {{ opacity: 1, scale: 1, rotation: -3, duration: 0.25, ease: "back.out(2.6)" }}, {CARD + 0.1});
    for (let i = 0; i < 6; i++) tl.to("#end-line", {{ x: i % 2 ? -8 : 8, duration: 0.05, ease: "none" }}, {CARD + 0.4} + i * 0.05);
    tl.to("#end-line", {{ x: 0, duration: 0.05 }}, {CARD + 0.7});

    window.__timelines["scene"] = tl;
  </script>
</template>
'''
open("compositions/scene.html", "w").write(scene)

index = f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #10131f; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
      <div id="scene" data-composition-id="scene" data-composition-src="compositions/scene.html" data-start="0" data-duration="{END}"
        data-track-index="0" data-track-kind="graphics" data-width="1080" data-height="1920"></div>
      <audio id="hum" class="clip" src="assets/hum.wav" data-start="{V}" data-duration="1.95" data-track-index="1" data-volume="1"></audio>
      <audio id="scream" class="clip" src="assets/scream.wav" data-start="{S}" data-duration="11.28" data-track-index="1" data-volume="1"></audio>
      <audio id="sfx-steps" class="clip" src="assets/sfx/steps.wav" data-start="0" data-duration="5.4" data-track-index="2" data-volume="1"></audio>
      <audio id="sfx-ticks" class="clip" src="assets/sfx/ticks.wav" data-start="{RISE}" data-duration="{round(RISE_T[-1] + 0.5, 2)}" data-track-index="3" data-volume="0.9"></audio>
      <audio id="sfx-pop" class="clip" src="assets/sfx/pop.wav" data-start="{round(RISE_END - 0.1, 2)}" data-duration="0.72" data-track-index="2" data-volume="1"></audio>
      <audio id="sfx-riser" class="clip" src="assets/sfx/riser.wav" data-start="{round(CARD - 1.4, 2)}" data-duration="1.5" data-media-start="2.07" data-fade-in="0.3" data-track-index="3" data-volume="0.9"></audio>
      <audio id="sfx-impact" class="clip" src="assets/sfx/impact-bass-1.wav" data-start="{round(CARD + 0.1 + 0.25 - 0.05, 2)}" data-duration="2.12" data-track-index="2" data-volume="1.2"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
'''
open("index.html", "w").write(index)
print("built")
