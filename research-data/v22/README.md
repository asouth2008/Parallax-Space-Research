# Parallax v22 research snapshot

- The unpacked research archive, including the SQLite database, is still being transferred.
- [observation-catalogs/](observation-catalogs/) contains the unpacked Roman detection archive. Its manifest identifies the individual catalogs and original data sources.
- [methods/](methods/) is a convenient source-code index copied from the research archive. The full directory layout for reproduction is under `research/`.
- [ARTIFACTS.json](ARTIFACTS.json) records size and SHA-256 for the original offline atlas and archives. The inventories retain the original file paths, sizes, and CRCs.

Start with the [observation archive manifest](observation-catalogs/manifest.csv). Open [the v22 offline viewer](../../parallax/Parallax.html). For the Roman Observations panel, use the **original Sky-data.zip**, or reconstruct identical bytes from the repository root with `python3 parallax/tools/rebuild_sky_data.py dist/Sky-data.zip`. An arbitrarily re-zipped folder will not work because the viewer uses fixed offsets.

Mission and catalog credit is described in [source rules](../SOURCES.md) and in the archive reference files. Apache 2.0 applies to the original Parallax code only, not third-party observations, papers, software, or images.
