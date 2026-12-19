# Rebuild latest · Parallax v29

Aaron South · 19 December 2026 · [Research ledger](README.md) · [Figures](FIGURES.md)

## Verify a release

Use [v28](https://github.com/asouth2008/Parallax-Space-Research/releases/tag/parallax-v28-data) as input. Sky-research-v28.zip must have SHA-256 `105a880e8de7ca6149f4295bf83679dd251b48bd0f366b0386f4befdd2061733`. The original Sky-data.zip remains `0d30d28771bd310da0088288b7a0bdf9febda077286838a1626e55c358c0e4c1`. The archived v28 database is `5b53e85efce57de0bca85b68a6652ca5607eb5095cb46ac3ecaa477995b383ac`. The baseline checkout is e42db3a2ee0ad2f973c6dbb0bcea685c1623b5bbd4ed3daa86645e639e8a48f2.

## Build from the v29 checkout

Use Linux and CPython 3.12.16. The release was built with SQLite 3.55.0 and zlib 1.4. Set base and sky to absolute paths for the two inputs above. Use new output paths. No mission downloads are required for this build.

```bash
set -e
python parallax/tools/build29.py pinned --baseline "$base"
python parallax/tools/build29.py local-build
cmp pinned/Parallax-v29.html local-build/Parallax-v29.html
cmp pinned/sky.sqlite local-build/sky.sqlite
python parallax/tools/pack29.py "$base" pinned/Parallax-v29.html pinned/sky.sqlite pinned/Sky-research-v29.zip
python research-data/v29/verify29.py pinned/Sky-research-v29.zip pinned/Parallax-v29.html "$sky" pinned/sky.sqlite
python research-data/v29/verify29.py parallax/Parallax-v29.html pinned/Parallax-v29.html
python -m unittest discover -s parallax/tests -v
python parallax/v29/smoke29.py pinned/Parallax-v29.html "$sky"
```

Playwright Python and an installed headless Chromium are needed for smoke29.py. Set PARALLAX_CHROME to the executable. PARALLAX_CAPTURE=yes writes local screenshots. Keep the published bytes pinned if compression or SQLite runtimes differ. Comparing two HTMLs with verify29.py checks the static source and every decoded payload. Python zipfile supports the archive's LZMA streams. Use Python 3.12 on Linux for extraction.

## Replay the analysis without downloading mission originals

Use NumPy 2.3.5, SciPy 1.17.0, Astropy 7.2.0 and pyarrow 26.0.1. Run `python research-data/v29/audit29.py pinned/sky.sqlite`. The same command from the extracted archive is `python v29/audit29.py sky.sqlite`. Rebuild the standalone viewer from that directory with `(cd cosmos && python make.py)`. Compare Parallax.html against the download. Launch the downloaded file itself in a current browser, offline. Choose Observations and attach the unchanged Sky-data.zip.

The numerical test starts from the extracted optical values, H I rings, normalized control arrays and v28 state. It recomputes pole draws, velocity, perspective, matched tracers, force and tidal estimates, candidate and controls, day-to-day transfer, estimator sensitivity and rank from the matched grid. The app payload is evidence29. Full WCS extraction and redraw require the original files below. A live re-query can return revised products. Check against products.csv (Webb byte ranges [byte0,byte1), first headerBytes bytes separately, Roman entire file), sources.json and both daily catalog ledgers before comparing results.

## Archive refresh in separate working space

Use an empty scratch directory. Set d to the absolute v29 research source directory and db to the absolute released SQLite path. Install curl, pdftotext, gwcs, asdf, roman-datamodels or compatible Roman ASDF extensions, lz4, Pillow and DejaVu Sans in addition to the analysis stack. A few gigabytes may transfer. A new snapshot should always retain its own metadata.

```bash
set -e
mkdir raw out
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for s in fetch phat collect more planes image dust
do
    python "$d/${s}29.py"
done
python "$d/disk29.py" "$db" --extract
python "$d/mass29.py" "$db"
python "$d/revisit29.py" --first --extract
python "$d/revisit29.py" --extract
python "$d/clock29.py" "$db"
python "$d/alias29.py" "$db" --extract
python "$d/assemble29.py"
python "$d/charts29.py"
```

Use an isolated working directory with only the pinned 74 and 116 F129 files for exact time-series replay. Resolve each id plus _cat.parquet via the URI in collect29.py. Check for failed requests and retry missing products. The scripts cache successful inputs. The viewer and database builders work entirely offline from the versioned project files. The archive packer preserves prior member streams where possible and re-encodes selected large catalog members losslessly. This never repacks the standalone observation archive.
