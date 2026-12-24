# Pictures and sounds

| What | From | Licence |
|---|---|---|
| Bronze head (stands in for the one in the story, which is a different head) | Ancestral Commemorative Head (uhunmwun-elao), Cleveland Museum of Art 1938.6 | CC0 |
| Hand | Arm of Eve, Albrecht Durer, 1507, Cleveland Museum of Art 1965.470 | CC0 |
| Man watching | Study of a man with hands in his pockets, Cleveland Museum of Art 2020.260 | CC0 |
| Auctioneer and crowd (a French print, not the 1957 sale) | The Auction House: The Auctioneer, after Honore Daumier, 1863, Cleveland Museum of Art 1921.1480 | CC0 |
| Treasures from Benin | Cleveland Museum of Art 1999.1, 1953.425 (plaques), 1938.5 and 1998.85 (staffs), 1968.284 (tusk), 1973.221 (hen), 1975.188 (hand coil) | CC0 |
| The king in exile | Ovonramwen Nogbaisi with his two wives in Calabar, c1912 (cut from the group), Wikimedia Commons, photographer unknown | Public domain |
| The palace after the attack | Interior of Oba's compound burnt during siege of Benin City, 1897, Reginald Kerr Granville, Wikimedia Commons | Public domain |
| The university in Aberdeen | Marischal College, Aberdeen, Photochrom Print Collection (Library of Congress), Wikimedia Commons | Public domain |
| Palace, walking party, soldiers | Drawn in `tools/prep2.py`. The palace is an artist's impression from old descriptions | Ours |
| Sale tags | Props. The lot numbers are made up | Ours |
| Newspapers | Set in type by `tools/prep.py` from our own script. Props, not real 1897 newspapers | Ours |
| Paper sounds and music | Made in `tools/score.py` | Ours |
| Voice | Computer voice | |

The colours of the head are brightened so it glows against the newsprint. Say in the caption that it is a similar head.

# Making it

1. `prep.py DOWNLOADS TEXTURES` and `prep2.py DOWNLOADS2 TEXTURES` cut the pieces.
2. `voice.py TAKE.wav VOICE.wav cues.js` places each phrase in the film and writes down when the important words fall.
3. `score.py VOICE.wav MIX.wav` makes every sound and note, on the same times.
   Times in the code are drawn times. The finished film plays the same frames at 25 a second instead of 30 (`K = 1.2` in `voice.py`), so the voice can be slower without redrawing: `ffmpeg -i drawn.mp4 -i MIX.wav -vf "setpts=N/(25*TB)" -r 25 ...`
4. `node render.cjs TEXTURES THREE_BUILD OUT.mp4 FROM TO WIDTH SAMPLES` draws frames. `engine.js` is the paper, `film.js` the first
   scene, `scenes.js` the other nine, `main.js` puts them together.

Look at moments first: `node render.cjs TEXTURES THREE_BUILD OUT_DIR stills 405 6 2.6 11.05`. With `PAGE=board` it draws the
storyboard instead (`board.js`, pictures 1 and 3 to 12).

The last wall has 1,025 places: 14 filled, the rest empty, so "more than nine hundred" can be counted.
