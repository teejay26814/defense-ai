# It Rained Meat

A 65 second 2.5D cartoon of a true story: the Kentucky meat shower of 3 March 1876. All drawn with code, no paid tools.

Status: full film made: `rained-meat.mp4` (65 seconds, 1080x1920, 30 frames a second, loops).

- `meat-scenes.jpg` all thirteen pictures on one sheet, `scenes/` each one full size
- `story/` characters and props (`cast.py`), places (`sets.py`), cameras, light and timing (`plano.py`), acting and captions (`cena2d.py`)
- `./rough.sh WIDTH SAMPLES SCALE "SCENE:FRAME ..."` draws quick pictures, `./full.sh 720 12 1 "..."` draws finished ones (needs the 2.5D skill installed and the work folder path set inside `shot.sh` and `shotf.sh`)
- `voice.py` lays the narrator's lines on the timeline, `score.py` makes the tune and every sound with maths (the falling plops are the melody), `finish.py` checks for glitches and joins picture and sound

## Script (two spoken lines, the rest is music and sounds)
| Seconds | What you see | What you hear |
|---|---|---|
| 0 to 2 | A steak lands in the soap pot and splashes the woman | plop, silence |
| 2 to 8 | She looks up. Clear blue sky | "Kentucky, 1876. A woman was making soap in her yard... when it started raining meat." |
| 8 to 17 | One on the fence, one on the roof, one on her hat, then all of it | plops become a bouncy tune |
| 17 to 24 | She hides under a washtub. The dog has the best day of its life | tune gets bigger |
| 24 to 30 | It stops. Neighbours look over the fence one by one | tune drops out |
| 30 to 41 | Two men taste it. Sheep or deer? They argue | slow chewing, tune sneaks back |
| 41 to 47 | A scientist at a microscope slowly looks up | slow, curious |
| 47 to 59 | Very full vultures above the clouds. One is sick, then all | "The best guess? Vultures... being sick." |
| 59 to 63 | The two men stop chewing | silence |
| 63 to 65 | One last piece falls all the way into the pot, back to the start | plop |

## What is true and what is a joke
True: the date, Mrs. Crouch making soap outside under a clear sky, meat falling over a patch near Olympia Springs in Bath County, two men tasting it and guessing mutton or venison, scientists studying samples under microscopes. Vultures being sick is the leading explanation, not proven, so the film says "the best guess".
Jokes only: the washtub, the dog, the piece in the pot, the argument, the men finding out. The real pieces were small, and here they are drawn as big steaks so they read on a phone.

Sources: https://www.mentalfloss.com/history/kentucky-meat-shower-1876-history , https://blog.newspapers.com/when-meat-rained-down-on-kentucky/ , https://www.scientificamerican.com/article/the-great-kentucky-meat-shower-mystery-unwound-by-projectile-vulture-vomit/
