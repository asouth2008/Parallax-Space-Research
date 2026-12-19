# Use Parallax v22 and its Roman data

Download [the ready-to-open atlas](Parallax.html). Reconstruct the exact Roman catalog ZIP from this checkout with:

```sh
python3 parallax/tools/rebuild_sky_data.py dist/Sky-data.zip
```

Open the atlas locally, select Observations, and load that ZIP. An arbitrarily re-zipped folder changes the byte offsets. The separate scientific research archive is still being transferred. The viewer source builder can meanwhile use the original local `Sky-research.zip`: `python3 parallax/tools/build_viewer.py /path/to/Sky-research.zip`.
