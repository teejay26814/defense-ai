# Lagos danfo: 2.5D test picture

One scene, drawn two ways with the same characters: `test-no-blender.jpg` (three.js set) and `test-blender.jpg` (Blender set).

Characters, lens blur and finishing come from "Historias em codigo", copyright (c) 2026 LABS (github.com/paullabs), through the
2.5D skill in `.claude/skills/2-5d-skill`. Free to use in videos, monetized ones too; not for sale; keep this credit.
The danfo, the car, the road and the three.js set drawer are our own.

1. `python .claude/skills/2-5d-skill/scripts/short.py setup --install` gets the engine.
2. The sky is the engine's `ceu4_dia` texture graded towards violet; save it as `lagos_sky.webp` in the engine's `motor/tex` and as `sky.webp` in WORK.
3. `python tools/dump.py story A 30 WORK` writes the set and the camera.
4. `node tools/set.cjs WORK THREE_BUILD WORK/A 1080 28 30` draws the colour picture (`q`) and the distance picture (`zr`, high byte in red, low byte in green).
   Join the two bytes into a 16-bit `z0030.png`.
5. In the engine's `motor` folder: `python compoe.py STORY A 30 1 WORK WORK/k 1` puts the characters, lens blur and caption in.
