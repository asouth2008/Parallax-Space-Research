# Rebuild the offline v22 viewer

You need Python 3 and your local copy of `Sky-research.zip`, version 22.
The input archive is not bundled or mirrored with the source checkout.
The public research note and unit tests work without that archive.

```sh
python3 -m unittest discover -s parallax/tests -v
python3 parallax/tools/build_viewer.py /path/to/Sky-research.zip
```

The helper checks that the archive matches the pinned v22 snapshot, extracts
only the viewer assets into a temporary directory, and builds
`dist/Parallax.html`. It refuses to overwrite an existing output. Open the
generated file directly in a modern browser; no server is required.

The v22 baseline viewer was reproduced byte for byte. Its SHA-256 is
`a81346ff591fa7b00b80906dc77846deebe1a5a449c172dc1e1476726dc48fc7`.
A source edit or different compression runtime can change the output digest.

`cosmos/database.py` is the original v22 database builder preserved for
reference. It requires the full research input tree (including the records and
photometry directories) and the matching Python analysis environment from
the archive. It is not run by the viewer helper. Keep the database, original
telescope products, and generated viewer out of Git.

The v22 viewer snapshot is unchanged. The new Hebe note is separate and does
not add a marker to that snapshot.
