# The Printer Snitched

First look picture for a 3D story short: an office worker prints an anonymous letter at night, and the printer's hidden yellow dots give them away.

Made in code with Blender's Python module (`bpy`). The person is built from free CC0 MakeHuman data: body and face shapes from the `anny` Python package, clothes, hair and skin from the `ara3d-data` npm package. The data is not copied here.

`person.py` builds a dressed, posable person. `office.py` is the scene. `tex.py` draws the letter, dots, printer screen and city. `shot.py` renders. `corners.py`, `dots.py` and `finish.py` colour the dots and add the glow and words.
