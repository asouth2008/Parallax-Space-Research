# Rebuild Parallax v32 · Aaron South

Use the published v31 snapshot at e4a0715fba7e4e2cc1caad450cd5454c62a6c218560653156205fad09a9ed908 and [the four v31 assets](https://github.com/asouth2008/Parallax-Space-Research/releases/tag/parallax-v31-data). Pin inputs before building.

```text
0af55194969ac928532930f99607663e7eca186fc0e1a110ee170b5ff7c07156  Parallax-v31.html
6a8e4b4a65d7b034e777be6b7b235468fbc9e213fbee77e80936eff65e0fe7b4  Parallax-v31.sqlite
c98b27c13b52a0e2bda702b334077b39c71916bc87d1eff0ee073509469a906b  Sky-research-v31.zip
0d30d28771bd310da0088288b7a0bdf9febda077286838a1626e55c358c0e4c1  Sky-data.zip
```

## From the repository root

Use a clean checkout with original line endings. Python 3.12.16, Linux x86-64 with sqlite3, zlib and liblzma. Put the input archives under inputs. Use new output paths. Keep v31 and its native SQLite unchanged.

```sh
python3 -m unittest discover -s parallax/tests -v
python3 parallax/tools/build32.py work --baseline inputs/Sky-research-v31.zip
python3 research-data/v32/join32.py work/Parallax-v32.sqlite
cmp work/Parallax-v32.sqlite work/sky.sqlite
cmp work/Parallax-v32.html parallax/Parallax-v32.html
python3 parallax/tools/pack32.py inputs/Sky-research-v31.zip work/Parallax-v32.html work/sky.sqlite work/Sky-research-v32.zip
python3 research-data/v32/verify32.py work/Sky-research-v32.zip work/Parallax-v32.html inputs/Sky-data.zip work/sky.sqlite
python3 research-data/v32/replay32.py
python3 parallax/v32/smoke32.py work/Parallax-v32.html inputs/Sky-data.zip
```

Omit --baseline to rebuild with the checked-in v31 source assets and database instead. Outputs always use the full database. For the viewer from the research ZIP, extract with Python's zipfile module (ZIP method 14 required), change into cosmos, and run python3 make.py to produce ../Parallax.html. The archive includes sky.sqlite directly. The complete packer expects repository layout. Historical scripts only reconstruct their own releases. Unchanged science payloads are retained losslessly. Replaced source files are retained under v31-previous. For different compression libraries compare decoded payloads and code with python3 research-data/v32/verify32.py first.html second.html and distribute the pinned bytes.

GitHub's 104857600-byte cap is smaller than the 105054208-byte database. Keep parts/sky.sqlite.00 and .01 in the order and hashes specified by [RELEASE.json](RELEASE.json). Only join32.py or a verified byte concat should be used. No conversion, omitted tables, Git LFS or truncation. A standalone Parallax-v32.sqlite is byte-identical to the sky.sqlite inside the research ZIP. Older builds still read their native databases.

## Replay and remeasurement

The offline replay needs NumPy. It recomputes the optical gradient, redshift distances by quadrature and the robust velocity holdouts from 0.01 K spectra, plus visual-arc and Roman controls. It cannot replace remeasurement from the individual calibrated frames. Playwright with Chromium is needed for the browser test. Set PARALLAX_CHROME to a compatible headless shell or install the Playwright browser. Smoke tests use offline file URLs at 1366×900 and 390×844, the new controls and legacy routes, and the first and last catalogs. All 414 offsets and payload lengths are tested separately.

For raw work use several GB of temporary storage, public network access, Python 3.12, NumPy 2.3.5, SciPy 1.17, Pillow, Astropy 7.2, GWCS, ASDF, lz4, pyarrow and the archived v29–31 modules. Extract the v31 science ZIP to base/extract and work from its parent’s parent. Place v32 scripts in a separate folder or use the repository paths below. The public snapshot changes, so freeze product IDs from products.csv, hash-check all ranges and check FileSet IDs before comparing. Use the exact catalog release and never treat a new calibration as a second observation. Ranges have exclusive upper byte offsets.

```sh
mkdir -p raw out/figures
D=research-data/v32
export PYTHONPATH="$D:base/extract/v31:base/extract/v30:base/extract/v29"
python3 "$D/fetch32.py"
python3 "$D/images32.py"
python3 "$D/older32.py"
python3 "$D/extra32.py"
python3 "$D/more32.py"
python3 "$D/spectra32.py"
python3 "$D/public32.py"
mkdir -p raw/3d
tar -xzf raw/gcat.tar.gz -C raw/3d
cp raw/djatable raw/dja44.json
python3 "$D/rays32.py"
python3 "$D/angles32.py"
python3 "$D/orient32.py"
python3 "$D/velocity32.py"
python3 "$D/flow32.py"
python3 "$D/depth32.py"
python3 "$D/arc32.py"
python3 "$D/south32.py"
python3 "$D/checksouth32.py"
python3 "$D/record32.py"
```

Confirm catalog hashes before extraction. Uncovered centers may log FAILED. A request can also fail transiently. Compare the resulting files with products.csv. No current search can guarantee the historical archive state. The compact data in this release are the reference for offline numerical validation. See [the guide](FIGURES.md) and [ledger](README.md).
