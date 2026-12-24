# Why Christ came (Christmas story, 81 seconds)

Drawn entirely by code. Script: `script.txt` up to the manger, then `script2.txt`. Voice: `voice.wav`.

| File | What it does |
|---|---|
| `tools/paint.py` | ink lines, leaves, trees, watercolour texture |
| `tools/people.py` | the people, the hand, the serpent, the burial cloths |
| `tools/sets.py`, `tools/sets2.py` | the painted places |
| `tools/film.py` | frames 0 to 500 (manger, garden, "Where are you?") |
| `tools/rest.py` | frames 501 to 2447 (everything after) |
| `tools/sound.py`, `tools/sound2.py` | music and sound effects: `python sound.py ../voice.wav full.wav 81.6` |
| `tools/tts.py`, `tools/tts2.py`, `tools/tight.py` | recording the voice and trimming its pauses |

Look at moments first: `python rest.py out.png 28.4 72.6 79`. Draw frames: `python rest.py out.mp4 501 651`.
Set `CACHE` to a folder for the painted sets; delete a set's `.npz` after changing it.

Bible passages behind the pictures: Genesis 3:7-15, Romans 5:12, Luke 2:7, John 1:14, Luke 19:10, Hebrews 4:15,
Luke 23:33-53, John 19:38-42, John 20:5-7, 1 Corinthians 15:3-4.
