# Rebuild latest · Parallax v28

Aaron South · 19 December 2026 · [Research ledger](README.md) · [Figures](FIGURES.md)

## Verify a release

Use [v27](https://github.com/asouth2008/Parallax-Space-Research/releases/tag/parallax-v27-data) as input. Sky-research-v27.zip must have SHA-256 `29fa77ed55433bfffb815a137863a69ebb60522d6f547663f166260e86956a17`. The original Sky-data.zip remains `0d30d28771bd310da0088288b7a0bdf9febda077286838a1626e55c358c0e4c1`. The archived v27 database is `71c0bc5c5759690f8e0056b2b884870a4de417211ef7bacca23014b97fa5c9f6`. The baseline checkout is 2baade9ba5395eafb8ed45f0669ec5f0df7f353b275be5892116e35361e7c29a.

## Build from the v28 checkout

Use Linux and CPython 3.12.16. The release was built with SQLite 3.55.0 and zlib 1.4. Set base and sky to absolute paths for the two inputs above. Use new output paths. No mission downloads are required for this build.

```bash
set -e
python parallax/tools/build28.py pinned --baseline "$base"
python parallax/tools/build28.py local-build
cmp pinned/Parallax-v28.html local-build/Parallax-v28.html
cmp pinned/sky.sqlite local-build/sky.sqlite
python parallax/tools/pack28.py "$base" pinned/Parallax-v28.html pinned/sky.sqlite pinned/Sky-research-v28.zip
python research-data/v28/verify28.py pinned/Sky-research-v28.zip pinned/Parallax-v28.html "$sky" pinned/sky.sqlite
python research-data/v28/verify28.py parallax/Parallax-v28.html pinned/Parallax-v28.html
python -m unittest discover -s parallax/tests -v
python parallax/v28/smoke28.py pinned/Parallax-v28.html "$sky"
```

Playwright 1.62 and a headless Chromium executable are needed for smoke28.py. Set PARALLAX_CHROME to the executable. The test uses file URLs and offline contexts. It opens Explore, exercises the map and projections, and visits Field research at 1366 × 900 and 390 × 844 and tests new and legacy interactions plus the local data ZIP. Phone-width emulation does not measure physical phone performance.

The repository includes the ready-to-open viewer and full SQLite at the two versioned paths. The packer uses standard ZIP method 14 for selected entries. It preserves all prior scientific payloads and losslessly recompresses selected deflated members and large catalogs to limit archive size. Use Python's zipfile for extraction. To rebuild the viewer from the research ZIP alone, extract into an empty folder, enter cosmos and run `python make.py`. This writes ../Parallax.html. The archive also contains earlier methods and prior hashes, plus the v28 tables and scripts under v28, numerical evidence under cosmos/assets/evidence28 and images under cosmos/figures28.

Use the exact published bytes when local SQLite or compression runtimes differ. The two-HTML mode of verify28.py compares static code and all decoded payloads. The repository RELEASE.json lists asset sizes, hashes and baseline pins. The research ZIP records hashes in SHA256SUMS.txt. Its separate viewer and original data ZIP are both covered by that manifest.

## Repeat the science

With an unmodified release, run `python research-data/v28/audit28.py pinned/sky.sqlite`. For the extracted archive run `python v28/audit28.py sky.sqlite` from the extraction root. The offline audit checks a small pinned reference ZIP, recomputes the spectrum comparison, 724 minute samples, contact models, bow-shock forecasts, selected Gaia sample, Webb visit dates and both Andromeda methods. The same inputs underlie the derived data in SQLite. A numerical replay does not constitute another observation.

To request the archive products again, set repo to the absolute path of the checkout and work in an empty external directory. Use Python 3.12, NumPy 2.3.5, SciPy 1.17.0, Astropy 7.2.0, Pillow 13, asdf 6.0.0 and gwcs 1.0.4 with ASDF astronomy schemas registered. The download step uses curl, several GB of transfer and temporary storage. Current archive versions, timestamps and search results can differ. The script checks all Webb headers and SCI byte ranges and full Roman CAL checksums. Temporary CAL originals are released after each cutout.

```bash
set -e
d="$repo/research-data/v28"
db="$repo/research-data/v27/sky.sqlite"
python "$d/retrieve28.py"
python "$d/limb28.py" "$db"
python "$d/planes28.py"
python "$d/knots28.py" "$db"
python "$d/gravity28.py" "$db"
python "$d/assemble28.py" "$db"
python "$d/reference28.py"
```

Compare out/ against the versioned CSVs, figures, knots.npz, evidence28 and inventory28. Use the archived reference28.zip for fixed live-service responses when needed. Science scripts write under raw/ and out/ relative to the working directory. [Method details](FIGURES.md) · [Observing and archive ledger](products.csv). The packer stores previous changed members in v27-previous, maintains the history of earlier checksums and supersedes the database with its full cumulative successor. Four large Parquet streams use lossless LZMA byte-position contexts. Sky-data.zip is separate and unchanged.
