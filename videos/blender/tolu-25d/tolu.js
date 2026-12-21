// Tolu — presenter character for Defense Coach videos.
// A 2D rig drawn as SVG: call toluSVG(options) to get the markup.
// Head is centred on (0,0); the shirt runs down to y≈420. Draw it inside a <g transform> to place it.
//
// options:
//   mouth: "smile" | "talk" | "o" | "smirk" | "flat"   (talk = open grin, scale it for lip-sync)
//   brows: "up" | "neutral" | "raised" | "worried" | "skeptic"
//   eyes:  "open" | "happy" | "wide" | "side"
//   arm:   "rest" | "point" | "palm"
//   id:    prefix for element ids, so several Tolus can share a page
(function (root) {
  const INK = "#1d1d2b";
  const SKIN = "#6a3e24";
  const SKIN_DARK = "#56311b";
  const SKIN_LIGHT = "#8c5634";
  const HAIR = "#1f1c24";
  const HAIR_DOT = "#38333f";
  const SHIRT = "#f5f7fb";
  const SHIRT_SHADE = "#dde3ee";

  function hair() {
    // scalloped short hair cap with a clean, straight hairline
    let bumps = "";
    for (let i = 0; i <= 16; i++) {
      const a = Math.PI * (1.05 + (i / 16) * 0.9);
      const x = Math.cos(a) * 96;
      const y = -22 + Math.sin(a) * 104;
      bumps += `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="10" fill="${HAIR}" />`;
    }
    let dots = "";
    let s = 11;
    const r = () => ((s = (s * 16807) % 2147483647) / 2147483647);
    for (let i = 0; i < 46; i++) {
      const x = -80 + r() * 160;
      const y = -120 + r() * 58;
      if (Math.abs(x) / 90 + Math.abs(y + 90) / 40 > 1.2) continue;
      dots += `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${(2.2 + r() * 2).toFixed(1)}" fill="${HAIR_DOT}" />`;
    }
    return `
      <g class="hair">
        ${bumps}
        <path d="M-96 -24 C-99 -88 -60 -122 0 -124 C60 -122 99 -88 96 -24 L89 -28 C87 -46 79 -55 64 -58 L-64 -58 C-79 -55 -87 -46 -89 -28 Z"
          fill="${HAIR}" stroke="${INK}" stroke-width="6" stroke-linejoin="round" />
        ${dots}
      </g>`;
  }

  function brows(kind) {
    const k = {
      neutral: ["M-64 -36 Q-42 -48 -16 -40", "M16 -40 Q42 -48 64 -36"],
      up: ["M-64 -42 Q-42 -56 -16 -48", "M16 -48 Q42 -56 64 -42"],
      raised: ["M-64 -36 Q-42 -48 -16 -40", "M16 -50 Q42 -64 64 -48"],
      worried: ["M-64 -34 Q-40 -38 -18 -50", "M18 -50 Q40 -38 64 -34"],
      skeptic: ["M-64 -30 Q-42 -36 -16 -32", "M16 -48 Q42 -60 64 -44"],
    }[kind || "neutral"];
    return k.map((d) => `<path d="${d}" fill="none" stroke="${INK}" stroke-width="10" stroke-linecap="round" />`).join("");
  }

  function eyes(kind, id) {
    const side = kind === "side" ? 6 : 0;
    if (kind === "squeeze") {
      // eyes screwed shut: > <
      return `<g id="${id}-eyes">
        <path d="M-60 -24 L-24 -12 L-60 0" fill="none" stroke="${INK}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" />
        <path d="M60 -24 L24 -12 L60 0" fill="none" stroke="${INK}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" />
      </g>`;
    }
    if (kind === "happy") {
      // smiling, squeezed eyes
      return `<g id="${id}-eyes">
        <path d="M-60 -10 Q-38 -26 -16 -10" fill="none" stroke="${INK}" stroke-width="7" stroke-linecap="round" />
        <path d="M16 -10 Q38 -26 60 -10" fill="none" stroke="${INK}" stroke-width="7" stroke-linecap="round" />
      </g>`;
    }
    const ry = kind === "wide" ? 17 : 12;
    const pr = kind === "wide" ? 6 : 8.5;
    const eye = (cx) => `
      <ellipse cx="${cx}" cy="-12" rx="22" ry="${ry}" fill="#ffffff" stroke="${INK}" stroke-width="4" />
      <circle cx="${cx + side}" cy="-11" r="${pr + 2}" fill="#3a2214" />
      <circle cx="${cx + side}" cy="-11" r="${pr - 3}" fill="${INK}" />
      <circle cx="${cx + side + 3}" cy="-15" r="2.6" fill="#ffffff" />
      <path d="M${cx - 23} ${-12 - ry * 0.35} Q${cx} ${-12 - ry * 1.45} ${cx + 23} ${-12 - ry * 0.35}" fill="none" stroke="${INK}" stroke-width="6" stroke-linecap="round" />`;
    return `<g id="${id}-eyes">${eye(-38)}${eye(38)}</g>`;
  }

  function mouth(kind, id) {
    const m = {
      smile: `<path d="M-46 60 Q0 112 46 60 Q0 72 -46 60 Z" fill="#3a1418" stroke="${INK}" stroke-width="5" stroke-linejoin="round" />
              <path d="M-39 63 Q0 76 39 63 L34 73 Q0 86 -34 73 Z" fill="#ffffff" />
              <path d="M-10 66 L-10 78 M10 66 L10 78" stroke="#d9dde6" stroke-width="2" />`,
      talk: `<path d="M-34 62 Q0 70 34 62 Q30 100 0 104 Q-30 100 -34 62 Z" fill="#3a1418" stroke="${INK}" stroke-width="5" stroke-linejoin="round" />
             <path d="M-29 65 Q0 72 29 65 L27 73 Q0 80 -27 73 Z" fill="#ffffff" />
             <ellipse cx="0" cy="94" rx="14" ry="6" fill="#b5544f" />`,
      o: `<ellipse cx="0" cy="78" rx="15" ry="19" fill="#3a1418" stroke="${INK}" stroke-width="5" />`,
      smirk: `<path d="M-26 72 Q6 84 34 62" fill="none" stroke="${INK}" stroke-width="7" stroke-linecap="round" />`,
      flat: `<path d="M-24 74 L24 74" fill="none" stroke="${INK}" stroke-width="7" stroke-linecap="round" />`,
      scream: `<path d="M-40 72 Q-30 46 0 44 Q30 46 40 72 Q36 100 0 102 Q-36 100 -40 72 Z" fill="#3a1418" stroke="${INK}" stroke-width="5" stroke-linejoin="round" />
               <path d="M-26 54 Q0 44 26 54 L24 60 Q0 52 -24 60 Z" fill="#ffffff" />
               <ellipse cx="0" cy="92" rx="18" ry="7" fill="#b5544f" />
               <path d="M-40 72 L-48 82 M40 72 L48 82" stroke="${INK}" stroke-width="5" stroke-linecap="round" />`,
    }[kind || "smile"];
    return `<g id="${id}-mouth">${m}</g>`;
  }

  function arm(kind) {
    // right arm (viewer's left) does the gestures; the other rests out of frame
    // a jointed arm: upper arm and forearm as two straight segments with a real elbow,
    // a crease on the inside of the bend, shading down one side, and a cuff at the wrist
    const limb = (S, E, W) => {
      const seg = (a, b) => `M${a[0]} ${a[1]} L${b[0]} ${b[1]}`;
      const nrm = (a, b) => { const dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy) || 1; return [-dy / l, dx / l]; };
      const off = (a, b, k) => { const n = nrm(a, b); return [[a[0] + n[0] * k, a[1] + n[1] * k], [b[0] + n[0] * k, b[1] + n[1] * k]]; };
      const [u1, u2] = off(S, E, 13), [f1, f2] = off(E, W, 11);
      const toward = (a, b, d) => { const dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy) || 1; return [a[0] + (dx / l) * d, a[1] + (dy / l) * d]; };
      const c1 = toward(E, S, 26), c2 = toward(E, W, 26);
      const cuffA = toward(W, E, 22);
      const cn = nrm(E, W);
      return `
        <path d="${seg(S, E)}" stroke="${INK}" stroke-width="64" stroke-linecap="round" />
        <path d="${seg(E, W)}" stroke="${INK}" stroke-width="56" stroke-linecap="round" />
        <path d="${seg(S, E)}" stroke="${SHIRT}" stroke-width="52" stroke-linecap="round" />
        <path d="${seg(E, W)}" stroke="${SHIRT}" stroke-width="44" stroke-linecap="round" />
        <path d="${seg(u1, u2)}" stroke="${SHIRT_SHADE}" stroke-width="12" stroke-linecap="round" />
        <path d="${seg(f1, f2)}" stroke="${SHIRT_SHADE}" stroke-width="10" stroke-linecap="round" />
        <path d="M${c1[0]} ${c1[1]} Q${E[0]} ${E[1]} ${c2[0]} ${c2[1]}" fill="none" stroke="${INK}" stroke-width="4" stroke-linecap="round" opacity="0.55" />
        <path d="M${cuffA[0] + cn[0] * 22} ${cuffA[1] + cn[1] * 22} L${cuffA[0] - cn[0] * 22} ${cuffA[1] - cn[1] * 22}" stroke="${INK}" stroke-width="5" stroke-linecap="round" />`;
    };
    const hand = (x, y, rot, pose) => {
      const fingers =
        pose === "point"
          ? `<path d="M-8 -10 L-8 -70" stroke="${INK}" stroke-width="22" stroke-linecap="round" />
             <path d="M-8 -10 L-8 -70" stroke="${SKIN}" stroke-width="11" stroke-linecap="round" />
             <path d="M6 -14 Q22 -18 22 -2 M10 2 Q26 0 24 16" fill="none" stroke="${INK}" stroke-width="5" stroke-linecap="round" />`
          : `<g stroke-linecap="round">
               ${[-18, -6, 6, 18].map((fx) => `<path d="M${fx} -6 L${fx * 1.25} -46" stroke="${INK}" stroke-width="18" /><path d="M${fx} -6 L${fx * 1.25} -46" stroke="${SKIN}" stroke-width="9" />`).join("")}
             </g>`;
      return `<g transform="translate(${x} ${y}) rotate(${rot})">
        ${fingers}
        <ellipse cx="0" cy="8" rx="27" ry="30" fill="${SKIN}" stroke="${INK}" stroke-width="5" />
        <path d="M-24 8 Q-40 -6 -34 -24" fill="none" stroke="${INK}" stroke-width="16" stroke-linecap="round" />
        <path d="M-24 8 Q-40 -6 -34 -24" fill="none" stroke="${SKIN}" stroke-width="7" stroke-linecap="round" />
      </g>`;
    };
    if (kind === "head") {
      const both = [-1, 1].map((d) => limb([118 * d, 240], [228 * d, 40], [92 * d, -98])).join("");
      return `<g class="arm">${both}</g>`;
    }
    if (kind === "point") return `<g class="arm">${limb([-118, 240], [-228, 252], [-204, 132])}${hand(-200, 106, -10, "point")}</g>`;
    if (kind === "palm") return `<g class="arm">${limb([-118, 240], [-235, 252], [-214, 142])}${hand(-210, 118, -12, "palm")}</g>`;
    return "";
  }

  function toluSVG(o = {}) {
    const id = o.id || "tolu";
    return `
    <g id="${id}">
      <!-- shirt -->
      <g id="${id}-body">
        <path d="M-150 420 L-146 250 Q-140 172 -60 150 L60 150 Q140 172 146 250 L150 420 Z" fill="${SHIRT}" stroke="${INK}" stroke-width="6" stroke-linejoin="round" />
        <path d="M-120 420 L-118 270 M120 420 L118 270" stroke="${SHIRT_SHADE}" stroke-width="10" stroke-linecap="round" />
        <path d="M-30 150 L0 210 L30 150 Z" fill="${SKIN_DARK}" />
        <path d="M-58 146 L-30 150 L-2 214 L-50 196 Z" fill="${SHIRT}" stroke="${INK}" stroke-width="5" stroke-linejoin="round" />
        <path d="M58 146 L30 150 L2 214 L50 196 Z" fill="${SHIRT}" stroke="${INK}" stroke-width="5" stroke-linejoin="round" />
        <circle cx="0" cy="246" r="5" fill="${SHIRT_SHADE}" stroke="${INK}" stroke-width="3" />
        <circle cx="0" cy="306" r="5" fill="${SHIRT_SHADE}" stroke="${INK}" stroke-width="3" />
      </g>
      ${arm(o.arm)}
      <!-- neck -->
      <path d="M-28 96 L-30 154 Q0 172 30 154 L28 96 Z" fill="${SKIN}" stroke="${INK}" stroke-width="6" stroke-linejoin="round" />
      <path d="M-28 118 Q0 132 28 118" fill="none" stroke="${SKIN_DARK}" stroke-width="8" />
      <g id="${id}-head">
        <!-- ears + studs -->
        <ellipse cx="-95" cy="2" rx="15" ry="22" fill="${SKIN}" stroke="${INK}" stroke-width="5" />
        <ellipse cx="95" cy="2" rx="15" ry="22" fill="${SKIN}" stroke="${INK}" stroke-width="5" />
        <circle cx="-97" cy="22" r="5" fill="#e9f3ff" stroke="${INK}" stroke-width="2.5" />
        <circle cx="97" cy="22" r="5" fill="#e9f3ff" stroke="${INK}" stroke-width="2.5" />
        <!-- face: long oval, narrower chin -->
        <path d="M0 -116 C62 -116 94 -72 94 -12 C94 52 60 110 0 116 C-60 110 -94 52 -94 -12 C-94 -72 -62 -116 0 -116 Z"
          fill="${SKIN}" stroke="${INK}" stroke-width="6" />
        <ellipse cx="0" cy="-74" rx="44" ry="14" fill="${SKIN_LIGHT}" opacity="0.55" />
        <ellipse cx="-62" cy="26" rx="16" ry="10" fill="${SKIN_DARK}" opacity="0.35" />
        <ellipse cx="62" cy="26" rx="16" ry="10" fill="${SKIN_DARK}" opacity="0.35" />
        ${hair()}
        ${brows(o.brows)}
        ${eyes(o.eyes, id)}
        <!-- broad nose -->
        <path d="M-7 -4 Q-9 16 -14 22 Q-28 26 -27 38 Q-24 49 -10 46 Q0 51 10 46 Q24 49 27 38 Q28 26 14 22 Q9 16 7 -4"
          fill="${SKIN}" stroke="${INK}" stroke-width="5" stroke-linejoin="round" />
        <ellipse cx="0" cy="30" rx="8" ry="6" fill="${SKIN_LIGHT}" opacity="0.8" />
        <!-- thin mustache -->
        <path d="M-32 58 Q-16 50 0 54 Q16 50 32 58" fill="none" stroke="${INK}" stroke-width="5" stroke-linecap="round" opacity="0.9" />
        ${mouth(o.mouth, id)}
        <!-- short goatee -->
        <path d="M-15 103 Q0 99 15 103 Q11 114 0 117 Q-11 114 -15 103 Z" fill="${HAIR}" opacity="0.92" />
        <path d="M-6 92 L6 92" stroke="${HAIR}" stroke-width="5" stroke-linecap="round" />
      </g>
    </g>`;
  }


  // Full rig: every brow, eye, mouth and arm variant drawn once, all hidden but the defaults.
  // Switch them by opacity on a timeline: #<id>-brows-<k>, #<id>-eyes-<k>, #<id>-mouth-<k>, #<id>-arm-<k>.
  function toluRig(id = "tolu") {
    const one = toluSVG({ id: id + "-x", mouth: "talk", brows: "neutral", eyes: "open", arm: "rest" });
    const pick = (re) => (one.match(re) || [""])[0];
    const body = pick(/<g id="[^"]*-body">[\s\S]*?<\/g>/);
    const neck = pick(/<!-- neck -->[\s\S]*?(?=<g id="[^"]*-head">)/);
    const headOpen = pick(/<g id="[^"]*-head">[\s\S]*?(?=<g class="hair">)/);
    const hairBlock = hair();
    const nose = pick(/<!-- broad nose -->[\s\S]*?(?=<g id="[^"]*-mouth">)/);
    const goatee = pick(/<!-- short goatee -->[\s\S]*?(?=<\/g>\s*<\/g>\s*$)/);
    const vis = (k, d) => (k === d ? 1 : 0);
    const variants = (name, keys, d, fn) =>
      keys.map((k) => `<g id="${id}-${name}-${k}" opacity="${vis(k, d)}">${fn(k)}</g>`).join("");
    return `
    <g id="${id}">
      ${body}
      ${variants("arm", ["point", "palm", "head"], "", (k) => arm(k))}
      ${neck}
      <g id="${id}-head">
        ${headOpen.replace(/<g id="[^"]*-head">/, "")}
        ${hairBlock}
        ${variants("brows", ["neutral", "up", "raised", "worried", "skeptic"], "neutral", (k) => brows(k))}
        ${variants("eyes", ["open", "happy", "wide", "side", "squeeze"], "open", (k) => eyes(k, id + "-e" + k))}
        <g id="${id}-wet" opacity="0">
          <path d="M-58 0 Q-38 8 -18 0" fill="none" stroke="#8fd3ff" stroke-width="6" stroke-linecap="round" />
          <path d="M18 0 Q38 8 58 0" fill="none" stroke="#8fd3ff" stroke-width="6" stroke-linecap="round" />
        </g>
        ${nose}
        ${variants("mouth", ["talk", "smile", "o", "scream", "flat"], "talk", (k) => mouth(k, id + "-m" + k))}
        ${goatee}
        <g id="${id}-tear" opacity="0">
          <path d="M-62 -16 Q-50 4 -62 14 Q-74 4 -62 -16 Z" fill="#8fd3ff" stroke="${INK}" stroke-width="4" />
          <circle cx="-65" cy="4" r="3" fill="#ffffff" />
        </g>
      </g>
      <g id="${id}-hoh" opacity="0">
        ${[-1, 1].map((d) => `<g transform="translate(${66 * d} -112) rotate(${-28 * d})">
          <ellipse cx="0" cy="0" rx="36" ry="27" fill="${SKIN}" stroke="${INK}" stroke-width="5" />
          ${[-14, 0, 14].map((fx) => `<path d="M${fx} -10 L${fx} 14" stroke="${SKIN_DARK}" stroke-width="4" stroke-linecap="round" />`).join("")}
        </g>`).join("")}
      </g>
    </g>`;
  }
  root.toluRig = toluRig;

  root.toluSVG = toluSVG;
})(typeof window !== "undefined" ? window : globalThis);
