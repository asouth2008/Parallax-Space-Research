# Rebuild latest · Parallax v31

Aaron South · Use the v31 repository root and a fresh output directory. Python 3.12.16 on Linux, sqlite3, zlib and XZ/liblzma via Python. No external downloads during the build. Release pins are in RELEASE.json. The earlier scripts under v22–v30 document previous versions.

Pin [v30](https://github.com/asouth2008/Parallax-Space-Research/releases/tag/parallax-v30-data), main faaeb18a44f75b52caaaeb84a0aa309cb76acfb6b4723ffa0e6c1d435d939abf. Keep Sky-data.zip unchanged.

```text
3152c2de7b2dcc1da82b39483735be221b38880ff79fc21872b7e6620d1dd8e8  Parallax-v30.html
bee97bc38865ae8fb51254c798a9c843662941aeba0865c7bab7ba3e070e2ea0  Parallax-v30.sqlite
cd9e58c89f40bcda0acebc30c87939ffeea55b8822a8a431d0b3f60df0ddc8da  Sky-research-v30.zip
0d30d28771bd310da0088288b7a0bdf9febda077286838a1626e55c358c0e4c1  Sky-data.zip
```

```sh
python parallax/tools/build31.py work --baseline inputs/Sky-research-v30.zip
python parallax/tools/pack31.py inputs/Sky-research-v30.zip work/Parallax-v31.html work/sky.sqlite work/Sky-research-v31.zip
python research-data/v31/verify31.py work/Sky-research-v31.zip work/Parallax-v31.html inputs/Sky-data.zip work/sky.sqlite
python research-data/v31/replay31.py work/sky.sqlite
python parallax/v31/smoke31.py work/Parallax-v31.html inputs/Sky-data.zip
```

Omit --baseline to build from the repository v30 data directory. Pack always starts with the pinned ZIP. Three stored JPEG streams and the SQLite file use lossless ZIP LZMA compression. The old release remains immutable. Use Python zipfile or another method-14 reader. Compression and SQLite bytes can vary with runtime. Use the pinned artifacts to publish. Verify logical viewer equality with `python research-data/v31/verify31.py first.html second.html`. Set PARALLAX_CHROME to a Chromium executable for Playwright. Tests use offline browser contexts, including the original 414 catalog offsets and the final entry. Replay uses NumPy and SciPy.

For the unpacked science ZIP, run `cd cosmos && python make.py` to generate Parallax.html one level up. The working sky.sqlite is at the ZIP root. The archive includes project code, derived evidence, a hash list and local previews. The release database is byte-identical to the copy in that archive. The repository's research-data/v31 directory corresponds to v31 in the archive with figures in cosmos/figures31 and evidence31 in cosmos/assets. Old asset digests remain in the old release and the v30-previous directory.

## Recheck the original products

The pinned numbers and 35×35 transient difference inputs support offline replay. Raw remeasurement needs public archive access, gigabytes of temporary space and multiple missions. Use a new workspace with the v30 archive expanded under base/extract, v31 sources at study and empty raw and out/figures directories. Set PYTHONPATH to the absolute study, base/extract/v30 and base/extract/v29 directories. Use Python 3.12, numpy 2.3.5, scipy 1.17, astropy 7.2, Pillow 13, gwcs, asdf, pyarrow and curl. Run `python study/recover31.py` for pinned targets. A changed upstream calibration fails its digest. Then run fields31.py, lanes31.py, echo31.py, returns31.py, checks31.py, sky31.py and arc31.py in that order from the workspace. Compare the resulting CSVs and JSON. Archive re-query and date audit are separate. fetch31.py, strip31.py, collect31.py, add31.py, deep31.py, record31.py and public31.py document the live searches. Search pages and candidate selection change over time. Do not substitute today's query results for the frozen rows.

For SQLite use the views time_atlas31, delay31, beam31, colors31, sequence31 and visits31. Earlier tables stay queryable. Products, coordinates and UTC times remain linked by product ID or by the documented aperture positions and block numbers.
