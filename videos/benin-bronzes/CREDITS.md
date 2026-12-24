# Pictures and sounds

| What | From | Licence |
|---|---|---|
| Bronze head (stands in for the one in the story, which is a different head) | Ancestral Commemorative Head (uhunmwun-elao), Cleveland Museum of Art 1938.6 | CC0 |
| Hand | Arm of Eve, Albrecht Durer, 1507, Cleveland Museum of Art 1965.470 | CC0 |
| Man watching | Study of a man with hands in his pockets, Cleveland Museum of Art 2020.260 | CC0 |
| Newspapers | Set in type by `tools/prep.py` from our own script. Props, not real 1897 newspapers | Ours |
| Paper sounds and music | Made in `tools/sound.py` | Ours |
| Voice | Computer voice | |

The colours of the head are brightened so it glows against the newsprint. Say in the caption that it is a similar head.

# Making it

`prep.py DOWNLOADS TEXTURES` cuts the pieces, `sound.py VOICE OUT.wav` makes the sound, and
`node render.cjs TEXTURES THREE_BUILD OUT.mp4 FROM TO WIDTH SAMPLES` draws frames (`film.js` holds every movement).
Look at moments first: `node render.cjs TEXTURES THREE_BUILD OUT_DIR stills 405 6 2.6 11.05`.
