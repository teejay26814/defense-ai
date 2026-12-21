// Draw every expression on top of the cleaned face plate, in the picture's own ink style. Output: assets/layers/face-*.jpg, eyes-*.png
const { chromium } = require("playwright"); const fs = require("fs"), path = require("path");
const root = path.resolve(__dirname, ".."); const b64 = (f) => "data:image/png;base64," + fs.readFileSync(path.join(root, f)).toString("base64");
const INK = "#170d0a", SK = "#8a5337", SH = "#54301f";
// eye(cx, cy, half width, top, bottom, iris x, iris y, iris r)
function eye(id, e, lines = true) {
  const { cx, cy, w, top, bot, ix, iy, r, sk = 0 } = e; const l = cx - w, R = cx + w;
  const lid = `C${l + w * .35} ${top - 1} ${R - w * .5} ${top - 2} ${R} ${cy + sk}`, low = `C${R - w * .4} ${bot + 2} ${l + w * .6} ${bot + 2} ${l} ${cy}`;
  return `<clipPath id="${id}"><path d="M${l} ${cy} ${lid} ${low} Z"/></clipPath>
   <g clip-path="url(#${id})"><rect x="${l - 5}" y="${top - 10}" width="${w * 2 + 10}" height="60" fill="#e2d6c9"/>
     <path d="M${l - 4} ${top - 8} H${R + 4} V${top + 4.5} Q${cx} ${top + 1} ${l - 4} ${top + 8} Z" fill="#8f7f7c" opacity=".55"/>
     <ellipse cx="${ix}" cy="${iy}" rx="${r * .86}" ry="${r}" fill="#24120c"/><ellipse cx="${ix}" cy="${iy + r * .35}" rx="${r * .55}" ry="${r * .5}" fill="#4d2a1a"/><ellipse cx="${ix}" cy="${iy}" rx="${r * .42}" ry="${r * .5}" fill="#080404"/>
     <circle cx="${ix + r * .36}" cy="${iy - r * .4}" r="${r * .25}" fill="#fffaf0"/></g>
   ${lines ? `<path d="M${l - 2.5} ${cy + .8} ${lid.replace(/^C/, "C")}" fill="none" stroke="${INK}" stroke-width="3" stroke-linecap="round"/>
   <path d="M${l + 3} ${cy + 4} C${l + w * .6} ${bot + 1.5} ${R - w * .4} ${bot + 1.5} ${R - 1} ${cy + sk + 2}" fill="none" stroke="${INK}" stroke-width="1.3" stroke-linecap="round" opacity=".85"/>
   <path d="M${l - 1} ${top - 1} C${l + w * .5} ${top - 7} ${R - w * .5} ${top - 7} ${R - 2} ${top + 1}" fill="none" stroke="${INK}" stroke-width="1.2" opacity=".6" stroke-linecap="round"/>
   <path d="M${l + 4} ${bot + 5} C${l + w * .7} ${bot + 9} ${R - w * .5} ${bot + 8} ${R} ${bot + 3}" fill="none" stroke="${SH}" stroke-width="1.6" opacity=".7" stroke-linecap="round"/>` : ""}`;
}
const wide = (nx, ny, fx, fy) => [{ cx: 371, cy: 602, w: 22.5, top: 586, bot: 613.5, ix: nx, iy: ny, r: 8.8 }, { cx: 445.5, cy: 608, w: 13, top: 594, bot: 619, ix: fx, iy: fy, r: 7.6 }];
const browUp = `<filter id="bl" x="-1" y="-1" width="3" height="3"><feGaussianBlur stdDeviation="2.6"/></filter><g filter="url(#bl)"><ellipse cx="465" cy="587" rx="9" ry="7" fill="#80503a"/><ellipse cx="405" cy="586" rx="13" ry="7" fill="#7c4a32"/></g><path d="M331 575 C340 563 356 556 374 556 C392 556 406 560 415 566 C419 570 416 575 411 574 C396 568 380 566 366 566 C352 566 340 570 331 575 Z" fill="${INK}"/>
  ${[345, 354, 363, 372, 381, 390, 399].map((x, i) => `<path d="M${x} ${566 - i * .2} q4 -4 9 -${5 - i * .3}" stroke="#4a3328" stroke-width=".9" fill="none"/>`).join("")}
  <path d="M443 580 C445 573 452 569 461 569 C468 569 473 571 475 574 L474 580 C466 576 454 575 443 580 Z" fill="${INK}"/>
  <path d="M417 556 q5 5 4 13 M426 560 q2 5 1 10" stroke="${SH}" stroke-width="1.6" fill="none" opacity=".7" stroke-linecap="round"/><path d="M352 547 Q384 539 418 546 M362 538 Q386 533 410 537" stroke="${SH}" stroke-width="1.5" fill="none" opacity=".55" stroke-linecap="round"/>`;
const mouth = `<path d="M366 694 C380 694 396 697 409 700.5 C417 700 424 698 429 696 C428 703 422 710 408 711 C390 711 374 704 366 694 Z" fill="#250b0c" stroke="${INK}" stroke-width="1.6" stroke-linejoin="round"/>
  <path d="M374 695.6 C388 696 398 698.5 409 701.5 C416 701 421 699.6 426 698 L424 702 C414 705 398 703 380 698.6 Z" fill="#cfc0b2"/>`;
const closed = (k) => k ? `<path d="M347 601 C356 612 380 613 392 605" fill="none" stroke="${INK}" stroke-width="3" stroke-linecap="round"/><path d="M352 607 l-3 4 M360 610 l-2 4.5 M370 611.5 l0 4.5" stroke="${INK}" stroke-width="1.3" stroke-linecap="round"/>
  <path d="M350 592 C360 586.5 382 586.5 390 594" fill="none" stroke="${INK}" stroke-width="1.6" opacity=".75" stroke-linecap="round"/><path d="M352 616 C364 621 380 620 390 614" fill="none" stroke="${SH}" stroke-width="1.6" opacity=".7"/>
  <path d="M432 608 C437 616 450 617 458 611" fill="none" stroke="${INK}" stroke-width="2.6" stroke-linecap="round"/><path d="M455 613 l2 4 M449 615 l1 4" stroke="${INK}" stroke-width="1.2" stroke-linecap="round"/><path d="M433 602 C440 596 452 596 458 601" fill="none" stroke="${INK}" stroke-width="1.5" opacity=".75"/>` : "";
const half = [{ cx: 370.5, cy: 602, w: 21, top: 599.5, bot: 610, ix: 374, iy: 605, r: 7 }, { cx: 445, cy: 609, w: 13.5, top: 606.5, bot: 617, ix: 446, iy: 612, r: 6.2 }];
const V = {
  half: ["build/noeyes.png", half, ""], closed: ["build/noeyes.png", null, closed(1)],
  shock: ["build/clean.png", wide(377, 603.5, 449, 610), browUp + mouth], cam: ["build/clean.png", wide(366, 600.5, 441.5, 607), browUp],
  up: ["build/clean.png", wide(361, 595, 438.5, 602), browUp + mouth], shutup: ["build/clean.png", null, closed(1) + browUp],
};
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1520 } }); const L = path.join(root, "assets/layers/");
  const shot = async (svg, bg, out, o) => { await p.setContent(`<body style="margin:0;background:${bg}">${svg}`); await p.waitForTimeout(60); await p.screenshot({ path: L + out, ...o }); };
  const wrap = (s) => `<svg width="1080" height="1520" viewBox="225 390 270 380" style="display:block">${s}</svg>`;
  await shot(wrap(`<image href="${b64("build/face.png")}" x="225" y="390" width="270" height="380"/>`), "#000", "face-base.jpg", { type: "jpeg", quality: 94 });
  for (const [k, [plate, eyes, extra]] of Object.entries(V)) {
    const e = eyes ? eyes.map((q, i) => eye(k + i, q)).join("") : "";
    await shot(wrap(`<image href="${b64(plate)}" x="225" y="390" width="270" height="380"/>${extra}${e}`), "#000", `face-${k}.jpg`, { type: "jpeg", quality: 94 });
  }
  for (const k of ["shock", "cam"]) await shot(wrap(V[k][1].map((q, i) => eye("g" + i, q, false)).join("")), "#000", `eyes-${k}.jpg`, { type: "jpeg", quality: 94 });
  await b.close();
})();
