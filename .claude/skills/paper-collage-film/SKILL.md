---
name: paper-collage-film
description: Make a short film that looks like real cut and torn paper under a real light, built in code (three.js, Python, ffmpeg) - newsprint photos, one red, ransom-note words, rips, pop-up pages, one unbroken camera move. Use when the user asks for a paper collage video, cut-out or newspaper style, "like the Mona Lisa one", or a true story told with old photos. Not for drawn cartoons or stickman videos.
---

# Paper-collage film

Method learned from a public guide by @aygramm_ ("The Empty Wall", the 1911 Mona Lisa theft).
These are working notes in our own words. Make original films: do not remake that one shot for
shot, and credit the creator if the user posts about how it was made.

## What makes it work

1. **One object, one hole.** Find the single thing the story is about. Its missing shape is a
   hole in the wall, and the film keeps returning to it.
2. **One colour picture.** Everything is black-and-white newsprint plus one red (`#C41A18`) and
   cream paper. Only the main object is in full colour, so the eye finds it every time.
3. **First shot = last shot.** Start on the hole, end with the object back in it.
4. **No cuts.** The camera changes place only by diving through the hole, going through a door,
   or papers slapping over the lens.
5. **Every picture lands on the word that names it.**

A story fits if it is true and has one strong object in the middle (a painting, a mask, a ship,
a crown, a letter). If there is no object, choose another style.

## Order of work, with stops

| Step | Make | Stop for the user's OK? |
|---|---|---|
| 1 | Script, 45 to 60 s, short plain lines. Check every fact against two sources; leave out of the voice anything with only one. Show the sources. | Yes |
| 2 | The main shot only (usually the rip), about 7 s, until it looks like paper | Yes |
| 3 | Storyboard: every shot on one sheet, red boxes for pictures still missing | Yes |
| 4 | Missing pictures, and the voice in one take with word times. State any price first | Yes, if it costs money |
| 5 | Animate to the voice, then sound, then a 30 fps draft | Yes |
| 6 | Final render | |

If the user has already said to go ahead with everything, do not stop at each step; still stop
before spending money.

## Pictures

- Real archive photos first (Wikimedia Commons, Library of Congress). Record each file's licence
  and any credit it asks for in a `CREDITS.md` beside the film.
- Pictures the archives lack can be generated, on a transparent background, all with the same
  ending so they match the real ones: black-and-white press photo of the right year and place,
  glass-plate softness, grain, strong contrast, flat daylight, clean edges, no shadow, nothing
  cropped, no text.
- Make crowds four people at a time with clear gaps, seen from behind, then split them.
- Never make a fake photo of a real person. Use a real archive photo, or an invented stand-in
  (the original used a made-up cubist face where Picasso is mentioned).
- Do not pass a generated picture off as an archive photo when posting.

### Preparing each piece (Python)

- Remove the background (`rembg`), print it as newsprint dots small enough that faces still read.
- Photos: thin cream border made of straight scissor snips, not a smooth outline.
- Newspaper and coloured scraps: torn edge with a white paper core showing.
- Big words ("1911", "GONE"): ransom-note letters, each its own piece in a different font.
- The main object needs four matching pictures: whole sheet, sheet with the object torn out, the
  loose piece, and the white back of the piece.

## The paper engine (three.js)

- Everything is a function of time: `window.renderAt(t)`. No clocks, no unseeded randomness.
- Each piece is a slightly curved mesh with a paper bump texture that casts and receives shadows.
  At least three depth layers in every shot.
- Average many renders per frame, each with a tiny shift of lens, light and time. This gives real
  lens blur, soft shadows and motion blur, and is most of the difference between paper and flat
  pictures sliding about.
- Pieces step at 15 a second, like stop-motion. The camera stays smooth.
- Ways to move: slap on, slide in, stand up like a pop-up book, flip over, get swept away.
- The rip: about four pulls across the object, the freed paper curling to show its white back, a
  hand holding the edge, scraps falling, then the piece flying past the lens.
- Moves between pictures take 0.75 s or more. No slow drifting.

For phones make it 1080x1920, keep words in the middle, and check each word at its **last**
moment on screen, not when it lands.

## Sound

- A paper sound for every action: rips on each pull, slaps, page turns, a lock, a pencil.
- Quiet sneaky plucked strings, about 20 dB under the voice. Music starts on the rip, **stops dead**
  at the big discovery (hold about 2.5 s of silence), comes back on the escape, and its last note
  lands on the last action.

## If it looks wrong

| Problem | Fix |
|---|---|
| Flat | Third layer, more curl, longer and softer shadows |
| Moves are a smear | 0.75 s or longer, less time shift between the averaged renders |
| A shot feels dead | Give someone in it a small job: searching, leaning in, taking a photo |
| Half good | Score it out of 10, list what would raise the score, fix the top item, repeat |

Before sending: look at a still at every key word, and scan all frames for blinks and dark frames.

## In the cloud container (checked December 2026)

- three.js installs from npm and draws in the pre-installed Chromium with
  `--use-angle=swiftshader --enable-unsafe-swiftshader --ignore-gpu-blocklist`. Serve the page over
  localhost; modules do not load from `file://`.
- There is no graphics card. Twenty shadowed pieces took about 0.39 s per render at 1080x1920 and
  0.18 s at 720x1280. At 32 renders a frame, 50 s of 30 fps video is about 5 hours. So use 1 render
  for layout, 8 at 720x1280 for drafts (about 35 minutes), and settle the final with the user:
  8 to 12 renders at full size takes 1.5 to 2 hours. Render in the background, in pieces.
- `rembg` and Kokoro (free voice) are not installed, but their model hosts are reachable.
- Wikimedia, Library of Congress, archive.org, Openverse, Pixabay and ElevenLabs were **blocked** by
  the network settings. For real photos, ask the user to allow the exact hosts needed, or to send
  the photos.
- Paper sounds can be made in Python from shaped noise. See `videos/christmas/tools/sound.py` for the
  music and effects tools, and `videos/ugu-zoom` for one-take voice timing.
