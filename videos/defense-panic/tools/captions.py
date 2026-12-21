import json
# line start (absolute s), speaker, groups of (text, start-in-line), line end-in-line
lines = [
  (0.40, "ex", [("So.",0.11),("Why",1.67),("did you",2.5),("choose a",3.38),("survey?",4.5)], 5.62),
  (6.35, "st", [("Because...",0.06),("it was",1.72),("the easiest?",2.3)], 3.77),
  (10.45, "ex", [("Interesting.",0.07),("Very...",1.76),("very",4.07),("interesting.",5.78)], 6.56),
  (17.35, "st", [("I should",0.06),("have",0.6),("practiced.",0.9)], 1.41),
]
divs, js = [], []
n = 0
for base, who, groups, lend in lines:
    for i, (text, s) in enumerate(groups):
        start = round(base + s, 2)
        end = round(base + (groups[i+1][1] if i + 1 < len(groups) else lend + 0.25), 2)
        end = min(end, round(start + 1.75, 2))
        dur = round(end - start, 2)
        cid = f"cap-{n}"
        divs.append(f'    <div id="{cid}" class="clip cap {who}" data-start="{start}" data-duration="{dur}"><span class="w">{text}</span></div>')
        js.append(f'    pop("#{cid} .w", {start}, {end});')
        n += 1
html = f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    .cap {{
      position: absolute; left: 120px; right: 200px; top: 1060px; height: 180px;
      display: flex; align-items: center; justify-content: center; text-align: center;
      overflow: visible;
    }}
    .cap .w {{
      display: inline-block;
      font-family: "Archivo Black", sans-serif; font-size: 86px; line-height: 1;
      color: #ffffff; letter-spacing: -0.01em;
      -webkit-text-stroke: 16px #10131f; paint-order: stroke fill;
      text-shadow: 0 8px 0 rgba(16, 19, 31, 0.45);
    }}
    .cap.st .w {{ color: #ffe36e; }}
  </style>
  <div id="root" data-composition-id="captions" data-width="1080" data-height="1920">
{chr(10).join(divs)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    function pop(sel, start, end) {{
      tl.fromTo(sel, {{ scale: 0.55, opacity: 0, y: 14 }}, {{ scale: 1, opacity: 1, y: 0, duration: Math.min(0.14, end - start - 0.1), ease: "back.out(2.4)" }}, start);
      tl.to(sel, {{ opacity: 0, duration: 0.06, ease: "power2.in" }}, end - 0.06);
    }}
{chr(10).join(js)}
    window.__timelines["captions"] = tl;
  </script>
</template>
'''
open("compositions/captions.html", "w").write(html)
print(n, "caption groups")
