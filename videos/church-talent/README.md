# Church talent (39 seconds)

Animated scenes for a sermon excerpt. `m`, `band`, `side`, `B`, `C`, `D` and `E` are the scene clips.
`seg.json` says which part of each clip plays when.

- `python join.py 0 10` draws seconds 0 to 10 (run at most two parts at once, for memory)
- `python join.py audio` mixes the sound

Then join the parts and the sound with ffmpeg.

The sermon audio (`cl.wav`, `end.wav`) and the finished video are left out on purpose: this
repository is public and the recording belongs to the speaker and their church. Get their
permission before posting.
