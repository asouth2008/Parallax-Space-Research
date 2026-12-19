# Rebuild the offline v22 viewer

The checked-in [Parallax.html](Parallax.html) is the exact offline v22 viewer.
The original research and Roman observations are unpacked under
[research-data/v22](../research-data/v22/). From the repository root, use
Python 3.11 or later:

```sh
python3 -m unittest discover -s parallax/tests -v
python3 parallax/tools/build_viewer.py --unpacked research-data/v22/research
python3 parallax/tools/rebuild_sky_data.py dist/Sky-data.zip
```

Open `dist/Parallax.html` in a modern browser. To access individual Roman
detections, use its Observations panel to select `dist/Sky-data.zip`.
The original viewer requires the ZIP's exact byte offsets. The reconstruction
helper checks the bytes against the pinned original archive digest; do not
substitute an arbitrary recompression.

If you already have the original v22 `Sky-research.zip`, this also works:
`python3 parallax/tools/build_viewer.py /path/to/Sky-research.zip`.
The builder writes to `dist/Parallax.html` by default and refuses to overwrite.
The baseline SHA-256 is
`a81346ff591fa7b00b80906dc77846deebe1a5a449c172dc1e1476726dc48fc7`.

[The research archive guide](../research-data/v22/research/README.md) contains
the full scientific workflow and requirements. The archive's own
`cosmos/database.py` needs that original hierarchy and Python environment.
The ready SQLite file is retained at `research-data/v22/research/sky.sqlite`.
