# Parallax v22 research snapshot

- [research/](research/) contains the unpacked research archive, with original scientific inputs, measurement tables, evidence, the SQLite database, analysis scripts, source records, and rebuild information.
- [observation-catalogs/](observation-catalogs/) contains the unpacked Roman detection archive. Its manifest identifies the individual catalogs and original data sources.
- [methods/](methods/) is a convenient source-code index copied from the research archive. The full directory layout for reproduction is under `research/`.
- [ARTIFACTS.json](ARTIFACTS.json) records size and SHA-256 for the original offline atlas and archives. The inventories retain the original file paths, sizes, and CRCs.

Start with the [v22 research README](research/README.md) and [archive sources](research/cosmos/records/source_urls.csv). Open [the v22 offline viewer](../../parallax/Parallax.html). For the Roman Observations panel, use the **original Sky-data.zip**, or reconstruct identical bytes from the repository root with `python3 parallax/tools/rebuild_sky_data.py dist/Sky-data.zip`. An arbitrarily re-zipped folder will not work because the viewer uses fixed offsets.

Mission and catalog credit is described in [source rules](../SOURCES.md) and in the archive reference files. Apache 2.0 applies to the original Parallax code only, not third-party observations, papers, software, or images.
