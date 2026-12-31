# The Printer Snitched

First look picture for a 3D story short: an office worker prints an anonymous letter at night, and the printer's hidden yellow dots give them away.

Made in code with Blender's Python module (`bpy`). The person is built from free CC0 MakeHuman data: body and face shapes from the `anny` Python package, clothes, hair and skin from the `ara3d-data` npm package. The data is not copied here.

`person.py` builds a dressed, posable person. `office.py` is the scene. `tex.py` draws the letter, dots, printer screen and city. `shot.py` renders. `corners.py`, `dots.py` and `finish.py` colour the dots and add the glow and words.

## 10-second test

`printer-snitched-10s.mp4` covers the first four lines of the story in five moving scenes. Its scripts are in `test-10s/`: `plan.py` (timing), `person.py` and `hair.py` (people), `kit.py` (rooms and props), `film.py` (the five scenes), `doc.py` and `award.py` (the letter and the framed award), `score10.py` (music and sounds) and `cut.py` (colour, captions, join). The voice is a synthetic one.

## Full film

`printer-snitched.mp4` is the whole story, 51.5 seconds, 1080x1920. The first five scenes come from the 10-second test. The scripts for the rest are in `full/`: `plan2.py` (timing), `film2.py` (all the new 3D scenes), `person.py` (people, with an option to keep the wrists under the sleeves), `code2d.py` (the yellow dots and the code close-up), `tex2.py` (cards, pages, printer screens), `voice.py` (joins the synthetic voice takes), `score_full.py` (music and sounds) and `cut_full.py` (colour, captions, join).

The glove scene needs `KW=1` set when drawing, which keeps the wrists.
