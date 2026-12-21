// 2:07am — one lit shot, drawn and animated entirely in code.
// buildScene(host) makes the SVG once; the returned draw(t) sets every moving part from time alone.
(function (root) {
  const INK = "#120d1c";
  const CX = 430, CY = 800, S = 1.15; // where the head sits in the frame
  const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
  const mix = (a, b, k) => a + (b - a) * k;
  const smooth = (k) => k * k * (3 - 2 * k);
  // keyed values: [[time, value], ...], eased between keys
  const key = (ks, t) => {
    if (t <= ks[0][0]) return ks[0][1];
    for (let i = 1; i < ks.length; i++)
      if (t < ks[i][0]) return mix(ks[i - 1][1], ks[i][1], smooth((t - ks[i - 1][0]) / (ks[i][0] - ks[i - 1][0])));
    return ks[ks.length - 1][1];
  };
  const rng = (s) => () => ((s = (s * 16807) % 2147483647) / 2147483647);

  // ---------- shapes ----------
  const HEAD = "M126 -128 C140 -96 144 -72 138 -46 C134 -28 130 -14 136 4 C146 26 148 48 140 70 C134 92 134 112 128 136 C122 172 104 214 74 228 C44 238 14 232 -14 218 C-58 196 -98 160 -118 116 C-134 80 -146 20 -146 -40 C-146 -110 -100 -160 -20 -166 C60 -170 112 -160 126 -128 Z";
  const HAIR = "M130 -122 C96 -134 20 -138 -56 -124 C-74 -120 -84 -108 -86 -88 L-92 -34 C-94 -14 -100 4 -110 10 L-122 -34 C-134 -50 -150 -46 -160 -22 C-176 -50 -186 -92 -184 -134 C-196 -150 -190 -174 -176 -182 C-180 -206 -160 -226 -140 -226 C-136 -248 -108 -262 -88 -254 C-76 -274 -44 -280 -26 -268 C-10 -284 24 -284 38 -268 C56 -278 86 -268 92 -250 C114 -252 134 -236 134 -216 C152 -208 158 -186 148 -170 C154 -152 146 -132 130 -122 Z";
  const EAR = "M-118 -22 C-136 -48 -172 -40 -172 -2 C-172 34 -152 72 -128 70 C-112 68 -108 48 -110 30 Z";
  const NECK = "M-112 110 C-108 180 -112 230 -138 276 L-60 372 L60 340 L40 220 Z";
  const TORSO = "M-140 262 C-200 290 -272 306 -306 356 C-344 414 -352 520 -356 640 L262 640 C258 540 252 440 216 380 C190 338 120 318 66 288 L-40 330 Z";
  const COLLAR_L = "M-142 238 C-160 256 -166 276 -164 292 L-96 402 L-14 362 C-66 330 -112 290 -142 238 Z";
  const COLLAR_R = "M44 246 C64 256 78 272 84 290 L70 380 L-14 362 C22 330 42 290 44 246 Z";
  const SLEEVE = "M-276 330 C-330 370 -362 450 -368 548 C-330 580 -262 588 -218 572 C-206 500 -200 440 -206 400 Z";
  const FOREARM = "M-352 540 C-366 590 -356 632 -316 642 C-220 652 -60 616 70 594 C110 590 150 600 196 588 C214 582 216 562 200 554 C222 552 226 534 206 528 C180 518 130 516 92 522 C-20 536 -140 556 -224 560 Z";
  const FAR_ARM = "M196 470 C230 520 246 560 252 640 L150 640 C150 590 156 540 150 500 Z";

  // a lit solid: flat colour, soft form shadow, warm rim on the left, cool key on the right, then ink
  let uid = 0;
  const solid = (d, fill, o = {}) => {
    const c = `cl${uid++}`;
    const w = o.w ?? 7;
    return `<clipPath id="${c}"><path d="${d}"/></clipPath>
      <g clip-path="url(#${c})"><path d="${d}" fill="${fill}"/>
        ${o.under || ""}
        ${(o.shade || []).map((s) => `<path d="${s}" fill="${o.shadeFill || "#1b1036"}" opacity="${o.shadeOp ?? 0.42}"/>`).join("")}
        <g class="cool" ${o.skin ? `style="mix-blend-mode:screen"` : ""}>${(o.cool || []).map((s) => `<path d="${s}" fill="${o.skin ? "#0f4a78" : "#8fdcff"}" opacity="${o.skin ? 0.62 : o.coolOp ?? 0.3}"/>`).join("")}
          ${o.coolRim ? `<path d="${d}" fill="none" stroke="url(#${o.coolRim})" stroke-width="${o.rimW || 26}"/>` : ""}</g>
        <g class="warm">${o.warmRim ? `<path d="${d}" fill="none" stroke="url(#${o.warmRim})" stroke-width="${o.rimW || 26}"/>` : ""}</g>
        ${o.over || ""}
      </g>
      <path d="${d}" fill="none" stroke="${INK}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"/>`;
  };
  const line = (d, w = 4, c = INK, o = 1) => `<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" opacity="${o}"/>`;

  function curls() {
    // small coil marks that follow the volume of the hair
    const r = rng(77);
    let a = "", b = "";
    for (let i = 0; i < 130; i++) {
      const x = -180 + r() * 330, y = -272 + r() * 150, q = 5 + r() * 6;
      const s = r() > 0.5 ? 1 : -1;
      const p = `M${x.toFixed(1)} ${y.toFixed(1)} q${q.toFixed(1)} ${(-q * s).toFixed(1)} ${(q * 1.7).toFixed(1)} ${(q * 0.3).toFixed(1)}`;
      if (x + r() * 80 > 40) b += p; else a += p;
    }
    return `<g class="warm">${line(a, 3.4, "#7a4a35", 0.65)}</g><g class="cool">${line(b, 3.4, "#6fb4e6", 0.4)}</g>`;
  }

  function background() {
    const r = rng(9);
    // Lagos at night through the window
    let city = "", lit = "";
    let x = 560;
    while (x < 1100) {
      const w = 46 + r() * 60, h = 90 + r() * 210;
      city += `<rect x="${x.toFixed(0)}" y="${(905 - h).toFixed(0)}" width="${w.toFixed(0)}" height="${h.toFixed(0)}" fill="${r() > 0.5 ? "#141b3f" : "#101634"}"/>`;
      for (let wy = 905 - h + 16; wy < 880; wy += 26) for (let wx = x + 9; wx < x + w - 12; wx += 18)
        if (r() > 0.66) lit += `<rect x="${wx.toFixed(0)}" y="${wy.toFixed(0)}" width="8" height="12" fill="${r() > 0.3 ? "#ffc66b" : "#bfe4ff"}"/>`;
      x += w + 2;
    }
    let rain = "";
    for (let i = 0; i < 70; i++) rain += `<path class="drop" d="M0 0 l-7 ${(34 + r() * 30).toFixed(0)}" stroke="#a9c8f5" stroke-width="2.4" opacity="${(0.18 + r() * 0.3).toFixed(2)}" stroke-linecap="round"/>`;
    // calendar
    let cal = "";
    for (let j = 0; j < 5; j++) for (let i = 0; i < 7; i++) cal += `<rect x="${76 + i * 26}" y="${392 + j * 27}" width="15" height="12" rx="2" fill="#7b6b80"/>`;
    // shelf of books
    const cols = ["#8f3340", "#2f5f73", "#b07a35", "#3d4a85", "#4e6b48", "#70406e", "#a65a3a"];
    let books = "", bx = 40, i = 0;
    while (bx < 300) {
      const w = 22 + r() * 20, h = 92 + r() * 52, lean = i === 6 ? 9 : 0;
      books += `<g transform="rotate(${lean} ${bx} 830)"><rect x="${bx.toFixed(0)}" y="${(830 - h).toFixed(0)}" width="${w.toFixed(0)}" height="${h.toFixed(0)}" rx="2" fill="${cols[i % 7]}" stroke="${INK}" stroke-width="5"/>
        <path d="M${bx + 5} ${830 - h + 18} h${w - 10} M${bx + 5} ${830 - h + 26} h${w - 10}" stroke="#f0d9a8" stroke-width="3" opacity=".6"/></g>`;
      bx += w + (lean ? 20 : 3); i++;
    }
    return `
      <rect x="-200" y="-200" width="1500" height="2300" fill="url(#wall)"/>
      <path d="M-200 118 H1300" stroke="${INK}" stroke-width="5" opacity=".55"/><rect x="-200" y="-200" width="1500" height="316" fill="#2a2140"/>
      ${line("M330 116 l-16 44 l12 26 l-20 40", 3, INK, 0.45)}${line("M40 1010 l30 26 l-8 30 l26 34", 3, INK, 0.4)}
      <g id="calendar">
        <rect x="62" y="316" width="206" height="226" fill="#d9cdbd" stroke="${INK}" stroke-width="6"/>
        <rect x="65" y="319" width="200" height="50" fill="#9c3440"/>
        <text data-layout-ignore x="165" y="356" text-anchor="middle" font-family="Atk" font-weight="700" font-size="34" fill="#f7eadb">DEC</text>
        ${cal}<path d="M196 462 c8 -14 36 -14 38 4 c2 18 -34 22 -42 6 c-6 -14 14 -24 34 -20" fill="none" stroke="#d2303c" stroke-width="6" stroke-linecap="round"/>
        <circle cx="165" cy="306" r="5" fill="${INK}"/>
      </g>
      <g id="window">
        <clipPath id="pane"><rect x="640" y="372" width="520" height="540"/></clipPath>
        <rect x="614" y="346" width="600" height="592" fill="#4a3a52" stroke="${INK}" stroke-width="7"/>
        <g clip-path="url(#pane)">
          <rect x="640" y="372" width="520" height="540" fill="url(#sky)"/>
          <circle cx="952" cy="470" r="110" fill="#9fb6ff" opacity=".10"/><circle cx="952" cy="470" r="44" fill="#dfe6ff" opacity=".85"/><circle cx="968" cy="460" r="38" fill="#26336e"/>
          ${city}<g id="citylights">${lit}</g>
          <g id="rain">${rain}</g>
          <path d="M640 372 L820 372 L640 640 Z" fill="#fff" opacity=".05"/>
        </g>
        <rect x="640" y="372" width="520" height="540" fill="none" stroke="${INK}" stroke-width="6"/>
        <path d="M868 372 V912 M640 640 H1160" stroke="${INK}" stroke-width="24"/><path d="M868 372 V912 M640 640 H1160" stroke="#4a3a52" stroke-width="13"/>
        <rect x="596" y="930" width="640" height="34" fill="#5b4862" stroke="${INK}" stroke-width="6"/>
      </g>
      <g id="shelf">${books}
        <g><rect x="300" y="764" width="0" height="0"/></g>
        <rect x="-40" y="830" width="400" height="26" fill="#6d4330" stroke="${INK}" stroke-width="6"/>
        <path d="M60 856 v46 l40 -46 M280 856 v46 l-40 -46" fill="none" stroke="${INK}" stroke-width="8"/>
      </g>`;
  }

  function face(id) {
    // near eye + far eye; everything that moves gets a class so the "in the dark" copy moves too
    const eye = (n, cx, cy, rx) => `
      <clipPath id="${id}${n}lid"><path class="${n}open" d=""/></clipPath>
      <path class="${n}open" d="" fill="${id === "dk" ? "#ffffff" : "#f3efe9"}"/>
      <g clip-path="url(#${id}${n}lid)">
        ${id === "dk" ? "" : `<path d="M${cx - rx - 6} ${cy - 50} h${rx * 2 + 12} v26 q${-rx} -16 ${-rx * 2 - 12} 4 Z" fill="#5a4a78" opacity=".45" class="${n}lidshade"/>`}
        <g class="${n}iris"><ellipse rx="${rx * 0.46}" ry="19" fill="#2a1510"/><ellipse class="pupil" rx="${rx * 0.25}" ry="10" fill="#07040a"/>
          <ellipse cx="${rx * 0.16}" cy="-7" rx="${rx * 0.13}" ry="5.5" fill="#fff"/><ellipse cx="${-rx * 0.18}" cy="8" rx="${rx * 0.08}" ry="3" fill="#9adfff" class="cool"/></g>
      </g>`;
    return eye("n", 0, 0, 44) + eye("f", 0, 0, 31);
  }

  function character() {
    const headOver = `
      <path d="M-150 -60 C-120 -30 -112 30 -112 90 L-70 170 L-30 240 L-200 240 L-200 -60 Z" fill="#1b1036" opacity=".34"/>
      <path d="M-160 -150 H150 V-92 C90 -112 0 -112 -76 -92 L-86 20 L-160 20 Z" fill="#1b1036" opacity=".36"/>`;
    return `
    <g id="body">
      <g id="fararm">${solid(FAR_ARM, "#cfd0de", { coolRim: "coolR", rimW: 40 })}</g>
      ${solid(TORSO, "#d6d3df", {
        shade: ["M-360 700 L-360 330 L-230 300 C-250 420 -190 520 -160 700 Z", "M-140 262 L-90 420 L-10 380 L84 300 L60 420 C20 470 -60 470 -110 430 Z", "M262 700 C200 640 120 600 20 620 L-60 700 Z"],
        shadeFill: "#4b3f78", shadeOp: 0.4,
        cool: ["M40 700 C96 600 120 480 96 330 L300 340 V700 Z"], coolOp: 0.42, warmRim: "warmL", coolRim: "coolR", rimW: 34,
      })}
      ${line("M-14 366 C-10 440 -8 540 -12 640", 4, INK, 0.75)}${line("M30 372 C34 440 34 540 30 640", 3, INK, 0.3)}
      <circle cx="9" cy="420" r="8" fill="#f1eef5" stroke="${INK}" stroke-width="4"/><circle cx="11" cy="500" r="8" fill="#f1eef5" stroke="${INK}" stroke-width="4"/>
      ${line("M190 420 C176 452 172 480 176 520", 4, INK, 0.5)}${line("M-120 520 C-90 530 -70 552 -62 580", 4, INK, 0.4)}
      ${solid(NECK, "#7a4730", { skin: 1, shade: ["M-130 100 L60 180 L56 262 C10 290 -60 270 -112 214 Z"], shadeOp: 0.62, cool: ["M10 236 L60 210 V360 L20 350 Z"], coolOp: 0.35, warmRim: "warmN" })}
      ${line("M-34 262 C-26 300 -20 330 -16 356", 4, INK, 0.5)}
      ${solid(COLLAR_L, "#e6e3ec", { warmRim: "warmN", rimW: 16, shade: ["M-142 238 C-130 300 -60 350 -14 362 L-30 340 Z"], shadeFill: "#4b3f78", w: 6 })}
      ${solid(COLLAR_R, "#e6e3ec", { coolRim: "coolR", rimW: 20, cool: ["M20 370 L60 250 L100 280 L80 390 Z"], w: 6 })}
    </g>
    <g id="head">
      ${solid(EAR, "#8a5136", { w: 6, warmRim: "warmH", rimW: 20 })}
      ${line("M-132 -12 C-152 -22 -160 0 -152 22 M-140 14 C-130 18 -130 34 -138 44", 4.5)}
      ${solid(HEAD, "#94583a", { skin: 1,
        under: headOver,
        cool: [
          "M150 -120 C120 -80 122 -52 112 -40 L122 4 C150 30 150 60 140 80 L150 -120 Z",
          "M22 58 C52 40 92 40 104 62 C128 30 160 20 160 60 L150 150 C130 220 90 250 40 240 C66 214 84 190 84 168 C76 140 40 104 22 58 Z",
        ],
        coolOp: 0.3, coolRim: "coolH", warmRim: "warmJ", rimW: 24,
        over: `<ellipse cx="-20" cy="78" rx="46" ry="26" fill="#b5533f" opacity=".16"/>
          <path d="M38 214 C44 192 62 188 76 190 C94 188 102 196 98 212 C84 240 50 240 38 214 Z" fill="#150e18" opacity=".88"/>
          <path d="M-120 120 C-90 170 -50 206 -4 226" fill="none" stroke="#150e18" stroke-width="16" opacity=".22"/>`,
      })}
      <g id="hairg">${solid(HAIR, "#1a131f", { w: 7, over: curls() + `<path d="M-200 -110 L-80 -110 L-86 20 L-200 20 Z" fill="url(#fade)"/>`, warmRim: "warmH", coolRim: "coolH", rimW: 20 })}</g>
      <g id="features">
        <g id="mouthg">
          ${line("M30 108 C44 98 62 98 72 102 C86 96 104 98 114 106", 7, "#1a1018", 0.55)}
          <clipPath id="mclip"><path class="mouth" d=""/></clipPath>
          <path class="mouth" d="" fill="#3a0f1a"/>
          <g clip-path="url(#mclip)"><path id="teeth" d="" fill="#efe9e6"/><ellipse id="tongue" cx="74" cy="176" rx="30" ry="15" fill="#b0484f"/></g>
          <path class="mouth" d="" fill="none" stroke="${INK}" stroke-width="6" stroke-linejoin="round"/>
          <path id="lip" d="" fill="none" stroke="#54261f" stroke-width="7" stroke-linecap="round" opacity=".8"/>
        </g>
        <g id="noseg">
          <path d="M70 20 C60 34 44 44 44 58 C48 80 74 82 86 72 C78 64 66 60 70 20 Z" fill="#1b1036" opacity=".22"/>
          <path class="cool" d="M96 30 C106 38 114 46 114 54 C108 50 100 50 95 44 Z" fill="#d9f4ff" opacity=".6"/>
          ${line("M94 20 C98 30 118 38 119 54 C119 74 98 78 86 71 C74 82 54 80 46 66 C43 55 48 46 56 42", 6)}
          ${line("M66 66 C72 60 80 62 84 68 M100 66 C104 62 110 62 112 64", 5)}
        </g>
        <g id="eyesg">
          <g id="bags">${line("M-40 34 C-20 46 18 46 36 32", 5, "#2a1230", 0.42)}${line("M80 32 C96 42 114 40 124 28", 5, "#2a1230", 0.42)}</g>
          ${face("lt")}
          <path class="ntop" d="" fill="none" stroke="${INK}" stroke-width="9" stroke-linecap="round"/><path class="nbot" d="" fill="none" stroke="${INK}" stroke-width="4.5" stroke-linecap="round"/>
          <path class="ftop" d="" fill="none" stroke="${INK}" stroke-width="8" stroke-linecap="round"/><path class="fbot" d="" fill="none" stroke="${INK}" stroke-width="4" stroke-linecap="round"/>
          <path id="ncrease" d="" fill="none" stroke="${INK}" stroke-width="4" stroke-linecap="round" opacity=".5"/>
        </g>
        <path id="nbrow" d="" fill="#150e18" stroke="#150e18" stroke-width="4" stroke-linejoin="round"/>
        <path id="fbrow" d="" fill="#150e18" stroke="#150e18" stroke-width="4" stroke-linejoin="round"/>
        <g id="furrow">${line("M-6 -112 C18 -118 50 -118 74 -112 M8 -98 C26 -102 46 -102 62 -98", 4, INK, 0.45)}</g>
      </g>
      <circle cx="-138" cy="58" r="9" fill="#e9f3ff" stroke="${INK}" stroke-width="4"/>
      <g id="sweat"><path d="M0 -20 C10 -4 14 4 14 12 A14 14 0 0 1 -14 12 C-14 4 -10 -4 0 -20 Z" fill="#a8dcff" stroke="${INK}" stroke-width="4"/><path d="M-6 10 a7 7 0 0 0 6 8" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/></g>
    </g>`;
  }

  function nearArm() {
    return `<g id="neararm">
      <path d="M-360 640 C-240 676 60 640 220 606 L220 590 L-300 600 Z" fill="#0c0714" opacity=".5"/>
      ${solid(FOREARM, "#8a5136", { skin: 1,
        shade: ["M-370 560 C-340 610 -200 620 70 580 L220 590 V680 H-370 Z"], shadeOp: 0.42,
        cool: ["M-60 520 C20 506 120 500 230 500 V572 C170 556 100 552 40 548 Z"], coolOp: 0.36, coolRim: "coolR", warmRim: "warmL",
      })}
      ${line("M206 528 C180 532 160 534 140 532 M200 554 C176 560 156 560 134 556", 4.5)}
      ${solid(SLEEVE, "#d6d3df", {
        shade: ["M-206 400 C-250 470 -300 520 -372 540 V600 H-200 Z"], shadeFill: "#4b3f78", shadeOp: 0.42, warmRim: "warmL", rimW: 34,
      })}
      ${line("M-226 420 C-240 450 -262 470 -286 482", 4, INK, 0.5)}${line("M-362 524 C-324 556 -266 562 -218 550", 4, INK, 0.4)}
    </g>`;
  }

  function desk() {
    return `
      <path d="M-200 1398 H1300 V2200 H-200 Z" fill="url(#wood)"/>
      ${line("M-200 1470 C200 1462 700 1484 1300 1468 M-200 1580 C300 1596 800 1566 1300 1588 M-200 1730 C300 1716 700 1748 1300 1726", 4, "#1c0f1c", 0.35)}
      ${line("M60 1520 q60 -14 120 0 M720 1660 q70 14 140 -4 M420 1800 q60 -12 130 2", 3, "#1c0f1c", 0.3)}
      <g class="warm"><ellipse cx="150" cy="1500" rx="420" ry="90" fill="#ffb066" opacity=".12"/></g>
      <g class="cool"><path d="M470 1420 L700 1410 L640 1560 L380 1500 Z" fill="#9fe0ff" opacity=".22"/></g>
      <path d="M-200 1398 H1300" stroke="${INK}" stroke-width="8"/>`;
  }

  function props() {
    const book = (y, x, w, c, label) => `<g><rect x="${x}" y="${y}" width="${w}" height="62" rx="5" fill="${c}" stroke="${INK}" stroke-width="6"/>
      <rect x="${x + 8}" y="${y + 6}" width="${w - 16}" height="8" fill="#fff" opacity=".10"/>
      ${label ? `<text data-layout-ignore x="${x + w / 2}" y="${y + 43}" text-anchor="middle" font-family="Atk" font-weight="700" font-size="29" fill="#f1cf7c">${label}</text>` : `<path d="M${x + 26} ${y + 8} v46 M${x + w - 26} ${y + 8} v46" stroke="#f1cf7c" stroke-width="5" opacity=".7"/>`}</g>`;
    return `
      <!-- laptop, seen from behind: the screen is what lights him -->
      <g id="laptop">
        <path d="M596 1532 L968 1590 L1040 1560 L1010 1610 L960 1622 L580 1560 Z" fill="#0c0714" opacity=".45"/>
        <path d="M600 1512 L520 1452 L700 1452 L966 1562 Z" fill="#59607c" stroke="${INK}" stroke-width="6" stroke-linejoin="round"/>
        <path d="M598 1516 L968 1572 L968 1590 L598 1534 Z" fill="#3b4160" stroke="${INK}" stroke-width="6" stroke-linejoin="round"/>
        <path d="M604 1512 L650 1176 C652 1164 662 1158 674 1160 L1010 1202 C1022 1204 1028 1212 1026 1224 L970 1566 Z" fill="url(#lid)" stroke="${INK}" stroke-width="8" stroke-linejoin="round"/>
        <g class="cool"><path d="M606 1506 L652 1176 C654 1166 662 1161 672 1162 L1010 1204" fill="none" stroke="#c9f2ff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></g>
        <g transform="translate(818 1376) skewY(8) rotate(2)"><circle r="40" fill="#e7e2ee" stroke="${INK}" stroke-width="5"/><path d="M-22 -4 L0 -16 L22 -4 L0 8 Z M-13 2 V14 Q0 24 13 14 V2" fill="#22305f"/></g>
        <g transform="translate(910 1476) skewY(8) rotate(-7)"><rect x="-104" y="-20" width="148" height="40" rx="5" fill="#e9b83f" stroke="${INK}" stroke-width="4"/><text data-layout-ignore x="-30" y="8" text-anchor="middle" font-family="Atk" font-weight="700" font-size="23" fill="#2a1530">B.Sc loading</text></g>
        ${line("M1000 1580 C1060 1600 1080 1660 1200 1640", 12, INK)}${line("M1000 1580 C1060 1600 1080 1660 1200 1640", 5, "#4c4764")}
      </g>
      <g id="stack">${book(1770, 610, 420, "#3b2352", "")}${book(1706, 636, 372, "#5e1f2f", "CHAPTERS 1-5")}
        <g transform="translate(884 1650)"><g id="steam">${line("M-14 -76 q-16 -22 0 -44 q14 -20 0 -42", 7, "#cfd6f5", 0.35)}${line("M16 -80 q-14 -20 0 -40 q14 -20 0 -38", 7, "#cfd6f5", 0.25)}</g>
          <path d="M44 -28 C80 -34 82 22 42 18" fill="none" stroke="${INK}" stroke-width="20"/><path d="M44 -28 C80 -34 82 22 42 18" fill="none" stroke="#2f6f78" stroke-width="9"/>
          <path d="M-46 -56 H46 L40 46 C38 56 -38 56 -40 46 Z" fill="#2f6f78" stroke="${INK}" stroke-width="7"/><path d="M-40 -48 H-22 L-20 46 H-34 Z" fill="#ffb066" opacity=".22" class="warm"/>
          <ellipse cy="-56" rx="46" ry="12" fill="#2a130d" stroke="${INK}" stroke-width="6"/></g></g>
      <g id="phone">
        <path d="M150 1750 L420 1722 L486 1846 L196 1882 Z" fill="#0c0714" opacity=".5"/>
        <path d="M156 1734 L414 1706 C424 1705 430 1708 434 1716 L484 1812 C488 1822 484 1828 474 1830 L204 1862 C194 1863 188 1860 184 1852 L146 1752 C143 1742 146 1735 156 1734 Z" fill="#1a1628" stroke="${INK}" stroke-width="7"/>
        <path d="M168 1746 L408 1720 L464 1816 L206 1846 Z" fill="#0d0a18"/>
        <g id="pscreen"><path d="M168 1746 L408 1720 L464 1816 L206 1846 Z" fill="#c8f3dc"/><path d="M204 1766 L396 1745 L416 1779 L220 1801 Z" fill="#ffffff"/><path d="M218 1772 L262 1767 L272 1788 L228 1793 Z" fill="#1f9d63"/>
          <path d="M278 1770 L384 1758 M286 1786 L360 1778" stroke="#4d5b66" stroke-width="6"/></g>
      </g>`;
  }

  function bulb() {
    return `<g id="bulb"><path d="M250 -200 V150" stroke="${INK}" stroke-width="8"/>
      <rect x="229" y="140" width="42" height="50" rx="8" fill="#2c2436" stroke="${INK}" stroke-width="6"/>
      <path d="M232 190 C200 214 196 268 224 286 C240 296 260 296 276 286 C304 268 300 214 268 190 Z" fill="#4b4254" stroke="${INK}" stroke-width="6"/>
      <g class="warm"><path d="M232 190 C200 214 196 268 224 286 C240 296 260 296 276 286 C304 268 300 214 268 190 Z" fill="#fff0c2" stroke="#ffcf7a" stroke-width="5"/></g></g>`;
  }

  const hgrad = (id, x1, x2, col, a) => `<linearGradient id="${id}" gradientUnits="userSpaceOnUse" x1="${x1}" x2="${x2}" y1="0" y2="0"><stop stop-color="${col}" stop-opacity="${a}"/><stop offset="1" stop-color="${col}" stop-opacity="0"/></linearGradient>`;

  root.buildScene = function (host) {
    host.innerHTML = `<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">
    <defs>
      <linearGradient id="wall" x1="0" y1="0" x2="1" y2="0.5"><stop stop-color="#6a4a5c"/><stop offset=".45" stop-color="#473759"/><stop offset="1" stop-color="#292747"/></linearGradient>
      <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#1a2457"/><stop offset="1" stop-color="#3d4688"/></linearGradient>
      <linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#6b3f38"/><stop offset=".4" stop-color="#4d2c36"/><stop offset="1" stop-color="#25162a"/></linearGradient>
      <linearGradient id="lid" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#6c7596"/><stop offset="1" stop-color="#363c5c"/></linearGradient>
      <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#94583a" stop-opacity="0"/><stop offset="1" stop-color="#7d4a33" stop-opacity=".85"/></linearGradient>
      ${hgrad("warmH", -190, -70, "#ffb469", 0.95)}${hgrad("warmJ", -146, -50, "#ffb469", 0.8)}${hgrad("warmL", -372, -190, "#ffb469", 0.9)}${hgrad("warmN", -160, -90, "#ffb469", 0.8)}
      ${hgrad("coolH", 160, 60, "#a6e8ff", 1)}${hgrad("coolR", 262, 20, "#a6e8ff", 0.95)}
      <radialGradient id="warmglow"><stop stop-color="#ffcf85" stop-opacity=".62"/><stop offset=".25" stop-color="#ffb060" stop-opacity=".26"/><stop offset="1" stop-color="#ff9a4a" stop-opacity="0"/></radialGradient>
      <radialGradient id="coolglow"><stop stop-color="#9fe4ff" stop-opacity=".5"/><stop offset="1" stop-color="#6cbcff" stop-opacity="0"/></radialGradient>
      <radialGradient id="phoneglow"><stop stop-color="#b9ffdc" stop-opacity=".55"/><stop offset="1" stop-color="#7effc0" stop-opacity="0"/></radialGradient>
      <radialGradient id="hole" gradientUnits="userSpaceOnUse" cx="560" cy="1080" r="760"><stop stop-color="#04040e" stop-opacity=".12"/><stop offset=".45" stop-color="#04040e" stop-opacity=".62"/><stop offset="1" stop-color="#04040e" stop-opacity=".95"/></radialGradient>
      <radialGradient id="vig" gradientUnits="userSpaceOnUse" cx="520" cy="960" r="1180"><stop offset=".5" stop-color="#070416" stop-opacity="0"/><stop offset="1" stop-color="#070416" stop-opacity=".72"/></radialGradient>
    </defs>
    <g id="cam">
      <g id="bg">${background()}<ellipse class="warm" cx="250" cy="250" rx="720" ry="720" fill="url(#warmglow)"/></g>
      ${bulb()}
      <g class="place">${character()}</g>
      <g id="deskg">${desk()}</g>
      <g class="place">${nearArm()}</g>
      <ellipse class="cool" cx="620" cy="1330" rx="330" ry="330" fill="url(#coolglow)" style="mix-blend-mode:screen"/>
      <g id="props">${props()}</g>
      <ellipse id="pglow" cx="310" cy="1700" rx="420" ry="420" fill="url(#phoneglow)" style="mix-blend-mode:screen"/>
      <rect id="dark1" x="-300" y="-300" width="1700" height="2600" fill="url(#hole)"/>
      <rect id="dark2" x="-300" y="-300" width="1700" height="2600" fill="#04040c"/>
      <g class="place"><g id="darkhead"><g id="darkeyes">${face("dk")}</g></g></g>
    </g>
    <rect width="1080" height="1920" fill="url(#vig)"/>
    </svg>`;
    const $ = (s) => [...host.querySelectorAll(s)];
    const el = (id) => host.querySelector("#" + id);
    const set = (s, k, v) => $(s).forEach((e) => e.setAttribute(k, v));
    const tr = (id, v) => el(id).setAttribute("transform", v);
    set(".place", "transform", `translate(${CX} ${CY}) scale(${S})`);
    const warm = $(".warm"), cool = $(".cool"), drops = $(".drop");
    const wOp = warm.map((e) => +(e.getAttribute("opacity") ?? 1)), cOp = cool.map((e) => +(e.getAttribute("opacity") ?? 1));
    const rr = rng(31), seeds = drops.map(() => [rr(), rr(), 1.5 + rr() * 0.9]);

    const F = (n) => n.toFixed(1);
    // an eye opening: o = 0 shut, 1 normal, 1.4 wide
    const eyePath = (cx, cy, rx, o, tilt) => {
      const up = 33 * o, dn = 25 * Math.min(o, 1.15), l = cx - rx, r = cx + rx;
      const top = `C${F(l + rx * 0.28)} ${F(cy - up * 1.28 + 6)} ${F(r - rx * 0.42)} ${F(cy - up * 1.34 + 4)} ${F(r)} ${F(cy + tilt)}`;
      const bot = `C${F(r - rx * 0.4)} ${F(cy + dn * 1.25 + 4)} ${F(l + rx * 0.5)} ${F(cy + dn * 1.3 + 4)} ${F(l)} ${F(cy + 4)}`;
      return { open: `M${F(l)} ${F(cy + 4)} ${top} ${bot} Z`, top: `M${F(l - 3)} ${F(cy + 6)} ${top}`, bot: `M${F(r - 5)} ${F(cy + tilt + 6)} C${F(r - rx * 0.4)} ${F(cy + dn * 1.25 + 4)} ${F(l + rx * 0.5)} ${F(cy + dn * 1.3 + 4)} ${F(l + 12)} ${F(cy + 12)}` };
    };
    const brow = (x1, y1, xm, ym, x2, y2, th) => `M${F(x1)} ${F(y1)} Q${F(xm)} ${F(ym)} ${F(x2)} ${F(y2)} Q${F(xm)} ${F(ym + th * 1.6)} ${F(x1)} ${F(y1 + 5)} Z`;

    const blinkAt = [0.55, 2.62, 3.7, 6.62, 9.72, 10.05, 11.5];
    const T = root.TWOAM;

    return function draw(t) {
      // ---- light ----
      const flick = t > T.cut - 0.28 && t < T.cut ? (Math.floor(t * 24) % 2 ? 0.35 : 1) : 1;
      const lamp = t < T.cut ? flick : clamp(1 - (t - T.cut) / 0.07);
      const lf = t > T.lap - 0.2 && t < T.lap ? (Math.floor(t * 20) % 2 ? 0.4 : 1) : 1;
      const lap = t < T.lap ? lf * (0.95 + 0.05 * Math.sin(t * 9.1)) : clamp(1 - (t - T.lap) / 0.09);
      const ph = key([[T.buzz, 0], [T.buzz + 0.12, 1], [T.cut - 0.5, 1], [T.cut - 0.2, 0]], t);
      warm.forEach((e, i) => e.setAttribute("opacity", F(lamp * wOp[i] * 100) / 100));
      cool.forEach((e, i) => e.setAttribute("opacity", F(lap * cOp[i] * (1 + 0.5 * (1 - lamp)) * 100) / 100));
      el("citylights").setAttribute("opacity", lamp);
      el("pscreen").setAttribute("opacity", ph); el("pglow").setAttribute("opacity", ph * (0.85 + 0.15 * Math.sin(t * 7)));
      el("dark1").setAttribute("opacity", (1 - lamp) * 0.96);
      el("dark2").setAttribute("opacity", (1 - lamp) * (1 - clamp(lap)));

      // ---- acting (keys are seconds) ----
      const B = T.buzz;
      const nod = key([[0.9, 0], [1.75, 1], [1.95, -0.35], [2.2, 0]], t); // dozing off, then jerking awake
      let open = key([[0, 0.62], [0.9, 0.56], [1.7, 0.1], [1.9, 0.95], [2.3, 0.72], [B + 0.25, 0.72], [B + 0.4, 0.92], [T.read, 0.86], [T.read + 0.35, 1.5], [T.cam - 0.1, 1.42], [T.cam + 0.2, 1.3], [T.cut, 1.25], [T.cut + 0.12, 1.5], [T.lap, 1.35], [T.lap + 0.15, 1.45], [T.shut, 1.15], [T.shut + 0.35, 0]], t);
      for (const b of blinkAt) { const k = 1 - clamp(Math.abs(t - b) / 0.09); open *= 1 - k; }
      open = Math.max(open, 0.02);
      const gx = key([[0, 0.55], [B + 0.18, 0.55], [B + 0.3, -0.75], [T.cam, -0.75], [T.cam + 0.13, 0.02], [T.cut + 0.18, 0.02], [T.cut + 0.3, -0.6], [T.cut + 0.62, -0.6], [T.cut + 0.74, 0.6], [T.lap + 0.25, 0.6], [T.lap + 0.4, 0]], t);
      const gy = key([[0, 0.5], [B + 0.18, 0.5], [B + 0.3, 0.75], [T.cam, 0.75], [T.cam + 0.13, 0.05], [T.cut + 0.18, 0.05], [T.cut + 0.3, -0.85], [T.cut + 0.62, -0.85], [T.cut + 0.74, 0.5], [T.lap + 0.25, 0.5], [T.lap + 0.4, 0]], t);
      const yaw = key([[0, 0], [B + 0.25, 0], [B + 0.55, -1], [T.cam + 0.02, -1], [T.cam + 0.35, -0.7], [T.cut + 0.3, -0.7], [T.cut + 0.7, 0], [T.lap + 0.3, 0], [T.lap + 0.6, -0.5]], t);
      const browUp = key([[0, -0.1], [0.9, 0.1], [1.7, 0.5], [1.9, 1], [2.3, 0], [T.read, 0], [T.read + 0.4, 1], [T.cam, 0.9], [T.cam + 0.3, 0.75], [T.cut, 0.7], [T.cut + 0.15, 1.05]], t);
      const worry = key([[T.read, 0], [T.read + 0.5, 1]], t);
      const jaw = key([[0, 0], [0.9, 0.05], [1.6, 0.3], [1.9, 0], [T.read + 0.15, 0], [T.read + 0.6, 0.62], [T.cam - 0.05, 0.55], [T.cam + 0.3, 0.12], [T.cut + 0.05, 0.12], [T.cut + 0.2, 0.5]], t);
      const wide = key([[0, 0], [T.read + 0.1, 0], [T.read + 0.5, -0.45], [T.cam, -0.45], [T.cam + 0.35, 0.35]], t);
      const recoil = key([[T.read, 0], [T.read + 0.4, 1], [T.cam, 0.8], [T.cut, 0.6]], t);
      const jolt = key([[T.cut, 0], [T.cut + 0.1, 1], [T.cut + 0.45, 0]], t);

      // ---- body ----
      const br = Math.sin(t * 1.9) * 3;
      const type = t < 0.95 || (t > 2.0 && t < B + 0.1) ? 1 : 0;
      tr("body", `translate(${F(-recoil * 6)} ${F(br * 0.6 + nod * 4 - jolt * 10 - 26)}) `);
      tr("head", `translate(${F(nod * 18 - recoil * 16 + yaw * 5)} ${F(br + nod * 34 - recoil * 14 - jolt * 20)}) rotate(${F(nod * 13 - recoil * 4 + yaw * -2.5 + Math.sin(t * 0.8) * 0.8)} -40 200)`);
      el("darkhead").setAttribute("transform", el("head").getAttribute("transform"));
      tr("neararm", `translate(0 ${F(br * 0.25 + type * Math.sin(t * 46) * 2.4 - jolt * 8)}) rotate(${F(type * Math.sin(t * 31) * 0.35)} -320 600)`);
      tr("fararm", `translate(0 ${F(type * Math.sin(t * 39 + 1) * 3)})`);

      // ---- face: features slide further than the skull, which reads as a head turn ----
      const fx = yaw * 20, fy = nod * 8 + (gy > 0 ? gy : gy * 1.4) * 4;
      tr("features", `translate(${F(fx)} ${F(fy)})`);
      tr("noseg", `translate(${F(yaw * 8)} 0)`);
      el("darkeyes").setAttribute("opacity", open < 0.06 && t > T.shut ? 0 : 1);
      el("darkeyes").setAttribute("transform", `translate(${F(fx)} ${F(fy)})`);
      const frx = 27 - yaw * 5; // the far eye opens up as he turns to us
      const n = eyePath(-2, 0, 45, open, -2), f = eyePath(101 - yaw * 3, -2, frx, open, 0);
      set(".nopen", "d", n.open); set(".fopen", "d", f.open);
      set(".ntop", "d", n.top); set(".nbot", "d", n.bot); set(".ftop", "d", f.top); set(".fbot", "d", f.bot);
      const small = key([[T.read, 1], [T.read + 0.3, 0.7], [T.cut + 0.1, 0.7], [T.lap + 0.1, 0.7], [T.lap + 0.6, 0.95]], t);
      const jit = worry * Math.sin(t * 57) * 0.7;
      set(".niris", "transform", `translate(${F(-2 + gx * 21 + jit)} ${F(1 + gy * 11)}) scale(${small})`);
      set(".firis", "transform", `translate(${F(101 - yaw * 3 + gx * 13 + jit)} ${F(-1 + gy * 11)}) scale(${small})`);
      const cy = -33 * open * 1.0;
      el("ncrease").setAttribute("d", `M-40 ${F(cy - 6)} C-22 ${F(cy - 20)} 18 ${F(cy - 22)} 36 ${F(cy - 8)}`);
      const bu = -browUp * 26;
      el("nbrow").setAttribute("d", brow(-54, -58 + bu + worry * 16, -20, -92 + bu + worry * 2, 44, -66 + bu - worry * 14, 17));
      el("fbrow").setAttribute("d", brow(130, -58 + bu + worry * 12, 116, -88 + bu, 76, -66 + bu - worry * 14, 15));
      el("furrow").setAttribute("opacity", worry);

      // mouth: x is its half width, j how far the jaw has dropped
      const w = 40 + wide * 22, j = jaw * 74, mx = 74 + yaw * 2, my = 142;
      const corner = my + wide * 8;
      set(".mouth", "d", `M${F(mx - w)} ${F(corner)} Q${F(mx - w * 0.4)} ${F(my - 9 - j * 0.12)} ${F(mx)} ${F(my - 4 - j * 0.1)} Q${F(mx + w * 0.4)} ${F(my - 9 - j * 0.12)} ${F(mx + w * 0.92)} ${F(corner - 2)} Q${F(mx + w * 0.8)} ${F(my + 4 + j)} ${F(mx)} ${F(my + 5 + j)} Q${F(mx - w * 0.85)} ${F(my + 4 + j)} ${F(mx - w)} ${F(corner)} Z`);
      el("teeth").setAttribute("d", `M${F(mx - w)} ${my - 20} H${F(mx + w)} V${F(my + 2 + j * 0.12)} Q${F(mx)} ${F(my + 9 + j * 0.16)} ${F(mx - w)} ${F(my + 2 + j * 0.12)} Z`);
      el("tongue").setAttribute("cy", F(my + 8 + j)); el("tongue").setAttribute("cx", F(mx));
      el("lip").setAttribute("d", `M${F(mx - 20)} ${F(my + 17 + j)} Q${F(mx)} ${F(my + 23 + j)} ${F(mx + 20)} ${F(my + 17 + j)}`);

      const sw = clamp((t - T.cam - 0.35) / 1.1);
      tr("sweat", `translate(${F(-74 + sw * 8)} ${F(28 + sw * sw * 96)}) scale(${F(clamp((t - T.cam - 0.35) / 0.18) * 100) / 100})`);
      el("sweat").setAttribute("opacity", t < T.lap ? 1 : 0);

      // ---- room ----
      drops.forEach((d, i) => { const [a, b, s] = seeds[i]; const y = ((b + t * s) % 1) * 640 + 330; d.setAttribute("transform", `translate(${F(640 + a * 560 - (y - 330) * 0.2)} ${F(y)})`); });
      tr("bulb", `rotate(${F(Math.sin(t * 1.3) * 1.1)} 250 -200)`);
      tr("steam", `translate(0 ${F(-6 + Math.sin(t * 1.6) * 6)}) skewX(${F(Math.sin(t * 1.2) * 7)})`);
      const bz = t > B && t < B + 0.7 ? Math.sin(t * 160) * 3 : 0;
      tr("phone", `translate(${F(54 + bz)} ${F(300 + bz * 0.4)}) scale(.83)`);

      // ---- camera: slow push, a hard punch-in when he looks at us, layers drift for depth ----
      const z = key([[0, 1.03], [T.read, 1.07], [T.cam - 0.05, 1.1], [T.cam + 0.22, 1.42], [T.cut, 1.46], [T.cut + 0.35, 1.2], [T.lap, 1.22], [T.shut + 0.4, 1.32]], t);
      const px = 450, py = key([[0, 960], [T.cam, 900], [T.cut, 860], [T.cut + 0.35, 960]], t);
      const sh = t > T.cut && t < T.cut + 0.3 ? Math.sin(t * 120) * 6 * (1 - (t - T.cut) / 0.3) : 0;
      tr("cam", `translate(${F(px + sh + (z - 1.03) * 250)} ${F(py)}) scale(${z.toFixed(4)}) translate(${-px} ${F(-py)})`);
      const dr = Math.sin(t * 0.45) * 8;
      tr("bg", `translate(${F(dr - (z - 1) * 60)} 0)`); tr("props", `translate(${F(-dr * 0.8 + (z - 1) * 50)} ${F((z - 1) * 30)})`);
      if (root.TWOAM_UI) root.TWOAM_UI(t);
    };
  };
  // beats, in seconds
  root.TWOAM = { buzz: 2.7, read: 4.9, cam: 6.4, cut: 7.9, lap: 9.15, shut: 12.35, end: 16 };
})(window);
