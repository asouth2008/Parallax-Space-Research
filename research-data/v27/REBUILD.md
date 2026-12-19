# Rebuild latest · Parallax v27

Aaron South · 19 December 2026 · [Research ledger](README.md) · [Figures](FIGURES.md)

## Verify a release

Use [v26](https://github.com/asouth2008/Parallax-Space-Research/releases/tag/parallax-v26-data) as input. Sky-research-v26.zip must have SHA-256 `6496317390e8491f2464d3cdb7fedfb465cf5ec20d9615faa1332a593e5580ef`. The original Sky-data.zip remains `0d30d28771bd310da0088288b7a0bdf9febda077286838a1626e55c358c0e4c1`. The archived v26 database is `5d9c147fdbd1028b6958521a320b1f9c1a78a78359dd765a2ba081f0002e839d`. The baseline checkout is 1a73d528c8759e71d1e2f0ce9207a51d74f4d37d38bb60438899500184370848.

## Build from the v27 checkout

Use Linux and CPython 3.12.16. The release was built with SQLite 3.55.0 and zlib 1.4. Set base and sky to absolute paths for the two inputs above. Use new output paths. No mission downloads are required for this build.

```bash
set -e
python parallax/tools/build27.py pinned --baseline "$base"
python parallax/tools/build27.py local-build
cmp pinned/Parallax-v27.html local-build/Parallax-v27.html
cmp pinned/sky.sqlite local-build/sky.sqlite
python parallax/tools/pack27.py "$base" pinned/Parallax-v27.html pinned/sky.sqlite pinned/Sky-research-v27.zip
python research-data/v27/verify27.py pinned/Sky-research-v27.zip pinned/Parallax-v27.html "$sky" pinned/sky.sqlite
python research-data/v27/verify27.py parallax/Parallax-v27.html pinned/Parallax-v27.html
python -m unittest discover -s parallax/tests -v
python parallax/v27/smoke27.py pinned/Parallax-v27.html "$sky"
```

Playwright 1.62 and a headless Chromium executable are needed for smoke27.py. Set PARALLAX_CHROME to the executable. The test uses file URLs and offline contexts. It opens the Field research entry point at 1366 × 900 and 390 × 844 and tests new and legacy interactions plus the local data ZIP. Phone-width emulation does not measure physical phone performance.

The repository includes the ready-to-open viewer and full SQLite at the two versioned paths. The packer uses standard ZIP method 14 for selected entries. It preserves all prior scientific payloads and losslessly recompresses selected deflated members to limit archive size. Use Python's zipfile for extraction. To rebuild the viewer from the research ZIP alone, extract into an empty folder, enter cosmos and run `python make.py`. This writes ../Parallax.html. The archive also contains earlier methods and prior hashes, plus the v27 tables and scripts under v27, numerical evidence under cosmos/assets/evidence27 and images under cosmos/figures27.

Use the exact published bytes when local SQLite or compression runtimes differ. The two-HTML mode of verify27.py compares static code and all decoded payloads. The repository RELEASE.json lists asset sizes, hashes and baseline pins. The research ZIP records hashes in SHA256SUMS.txt. Its separate viewer and original data ZIP are both covered by that manifest.

## Repeat the measurements

Use a separate empty working directory. Set repo to the absolute project checkout. This phase needs curl, about 1.4 GB of public downloads and temporary space. The tested numerical environment used NumPy 2.3.5, SciPy 1.17.0, Astropy 7.2.0, PyArrow 26.0.1 and Pillow 13.0.0. Keep Python assertions enabled.

```bash
set -e
d="$repo/research-data/v27"
mkdir -p raw out/figures
python "$d/sweep27.py"
python "$d/restore27.py" "$repo/research-data/v26/products.csv"
python "$d/gaia27.py"
python "$d/more27.py"
python "$d/star27.py"
python "$d/tess27.py"
python "$d/cyg27.py"
python "$d/inject27.py" "$repo/research-data/v26/products.csv"
python "$d/miri27.py"
python "$d/clock27.py"
python "$d/line27.py"
python "$d/join27.py" "$repo/research-data"
python "$d/blocks27.py" out
for f in stars registered cells blocks events recovery photometry windows
do
    cmp "out/$f.csv" "$d/$f.csv"
done
```

Use [products.csv](products.csv) to check filenames, byte ranges, SHA-256 values, dates and contexts. Rerun retrieval scripts for transient errors in a fresh directory. The 34 Parquet files and four Webb source or strip products use the v26 pins. Strip byte ranges are half-open. The other measured FITS products use full-file hashes. The tables are retrievals with exact queries, including source IDs stored as strings. Search responses, row order, embedded query times, release fields, the planetary archive and processing versions can change. Use the pinned build above to recover the release, and compare the numerical columns separately for a later archive query. The fresh-directory science replay used the same downloaded bytes. It is distinct from another observation.

[plots27.py](plots27.py) redraws the three SVG figures next to the saved evidence in a writable copy of this directory. The extracted research ZIP places the evidence and figures in cosmos, as described above. SQLite contains the detailed numbers including the optical inputs, cell counts, matching results, timing events, line windows and recovery curves. The supplementary block sensitivity table is generated from those data. Retain the v26 reconstruction path for earlier studies.
