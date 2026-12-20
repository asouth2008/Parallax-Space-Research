# Rebuild latest · Parallax v30

Aaron South · 20 December 2026 · [Research ledger](README.md) · [Figures](FIGURES.md)

## Verify a release

Use [v29](https://github.com/asouth2008/Parallax-Space-Research/releases/tag/parallax-v29-data) as input. Sky-research-v29.zip must have SHA-256 `c0506e309a3da542b8d80206f5dc274aa562f2d980962a06b05f499cc1462a60`. The original Sky-data.zip remains `0d30d28771bd310da0088288b7a0bdf9febda077286838a1626e55c358c0e4c1`. The archived v29 database is `a771a742661c3e43a92c30e761820dff1789e46192a4e6a08e22e3b54a64caef`. The baseline checkout is 48e8970d4b0052768a4440a4a2573cb36257532f9fd484089892309b4be02341.

## Build from the v30 checkout

Use Linux and CPython 3.12.16. The release was built with SQLite 3.55.0 and zlib 1.4. Set base and sky to absolute paths for the two inputs above. Use new output paths. No mission downloads are required for this build.

```bash
set -e
python parallax/tools/build30.py pinned --baseline "$base"
python parallax/tools/build30.py local-build
cmp pinned/Parallax-v30.html local-build/Parallax-v30.html
cmp pinned/sky.sqlite local-build/sky.sqlite
python parallax/tools/pack30.py "$base" pinned/Parallax-v30.html pinned/sky.sqlite pinned/Sky-research-v30.zip
python research-data/v30/verify30.py pinned/Sky-research-v30.zip pinned/Parallax-v30.html "$sky" pinned/sky.sqlite
python research-data/v30/verify30.py parallax/Parallax-v30.html pinned/Parallax-v30.html
python -m unittest discover -s parallax/tests -v
python parallax/v30/smoke30.py pinned/Parallax-v30.html "$sky"
```

Playwright Python and an installed headless Chromium are needed for smoke30.py. Set PARALLAX_CHROME to the executable. PARALLAX_CAPTURE=yes writes local screenshots. Keep the published bytes pinned if compression or SQLite runtimes differ. Comparing two HTMLs with verify30.py checks the static source and every decoded payload. Python zipfile supports the archive's LZMA streams. Use Python 3.12 on Linux for extraction.

## Replay v30 without downloads

Use a clean working folder with d set to the absolute path of research-data/v30 (or the extracted v30 directory). NumPy 2.3.5 suffices for the independent replay. The detailed fit also imports SciPy 1.17, Pillow 13 and Astropy 7.2.

```bash
set -e
python "$d/audit30.py"
mkdir -p out/figures
cp "$d/samples.npz" out/
python "$d/gas30.py"
python "$d/lens30.py"
for file in rays sectors sightlines robustness; do cmp "$d/$file.csv" "out/$file.csv"; done
python "$d/guide30.py" out/figures
```

The compressed samples carry each target beam's E and N offsets, CO support, normalized and zero-filled integrated CO, F062, F158, F770W, F300M, F1130W, F2100W, then four shifted ratios at 3.84″ and four at 0.32″. The last column is the extra marker. Fitted inputs use the same stored float32 values. Tiny library and BLAS differences can change final digits. For visual regeneration use DejaVu Sans. Run (cd cosmos && python make.py) from the extracted research archive to produce Parallax.html there. The archive's SHA256SUMS.txt names the separately delivered viewer and observation ZIP as well as all other members.

## Reacquire calibrated images

Use a separate, empty working folder. Set old to the absolute v29 directory alongside d. The v29 files cut29.py, fetch29.py, webb29.py and webb.csv are required. Install the scientific dependencies above plus asdf 6.0, gwcs 1.0.4, lz4 and PyMuPDF 1.26.6. Use curl with public HTTPS access. This step depends on mission services and published bytes which can change.

```bash
set -e
export PYTHONPATH="$d:$old"
mkdir -p out/figures
python "$d/fetch30.py"
python "$d/hubble30.py"
python "$d/retrieve30.py" "$old"
python "$d/parallel30.py" "$old"
python "$d/wide30.py"
python "$d/align30.py"
python "$d/gas30.py" --extract
python "$d/lens30.py" --extract
python "$d/records30.py" "$old"
cmp "$d/products.csv" out/products.csv
```

Check the log for failed transfers. Only repeat missing files. Pin the IDs and byte ranges in products.csv and check both digests before interpreting differences. Changes in MAST snapshots should be recorded separately. The PAWS map is sufficient. Do not use the whole cube for this replay. The angle and error-bar digitization depends on the exact Trick et al. PDF hash. The optional extra observing-history citation in sources.json was checked separately. No new mission observations are implied by a later file date.
