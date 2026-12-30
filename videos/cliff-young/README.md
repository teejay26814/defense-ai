# The Farmer Who Wouldn't Stop

A one minute 2.5D cartoon of a true story: Cliff Young, the 61 year old potato farmer who won the 1983 Sydney to Melbourne race. All drawn with code, no paid tools.

Status: finished. Watch `cliff-young.mp4` (62.7 seconds, 1080x1920, 30 frames a second).

- `cliff-scenes.jpg` all the scenes on one sheet, `scenes/` each one full size
- `cliff-voice.mp3` the narration, 62.7 seconds (computer voice)
- `story/` characters (`cast.py`), places (`sets.py`), cameras and light (`plano.py`), acting and captions (`cena2d.py`)
- `score.py` makes the music and soft sounds from maths and mixes them under the voice
- `job.sh` with `jobs.txt` draws the whole film in pieces, `chk.py` scans it for glitches
- `voice.py` shortens the silences and places each line on the timeline; speech speed is untouched
- `./shot.sh SCENE FRAMES WIDTH SAMPLES SCALE` draws pictures (needs the 2.5D skill installed and the work folder path set inside)

## What is true and what is a joke
Checked: his age, his farm, the distance, no false teeth because they rattled, trailing after day one, waking hours too early on the first night, rounding up stock on foot as a child, winning by about ten hours, sharing the prize.
Sources differ on how much of the 10,000 dollars he kept. He arrived in overalls and work boots and was given running shoes, so the shoes change at the start.
Jokes only: the snail, the kangaroo, the chair and tea, the giant clock, handing out the money on a bench.

Sources: https://en.wikipedia.org/wiki/Cliff_Young_(athlete) , https://en.wikipedia.org/wiki/Sydney_to_Melbourne_Ultramarathon , https://allthatsinteresting.com/cliff-young , https://www.mentalfloss.com/article/58193/secret-helped-untrained-runner-win-ultramarathon

## Fixes
- Wide eyes sometimes lost their dots or had them outside the eye. `ator()` in `story/cena2d.py` now scales the look direction, and those scenes were redrawn.
