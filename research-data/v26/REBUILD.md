# Rebuild latest · Parallax v26

Aaron South · 19 December 2026 · [Research ledger](README.md) · [Figures](FIGURES.md)

## Verify a release

Use [v25](https://github.com/asouth2008/Parallax-Space-Research/releases/tag/parallax-v25-data) as input. Sky-research-v25.zip must have SHA-256 `114527bd2d1b044155e270674ece6b4ae30bda84d5f9937cb3ee0bdb5940eed7`. The original Sky-data.zip remains `0d30d28771bd310da0088288b7a0bdf9febda077286838a1626e55c358c0e4c1`. The archived v25 database is `2bb78614e3fee0a6be364dd28920da9a0c7b4b82067fa873ed9b4fb92b036ed4`. The baseline checkout is 2cd2d03d419a25e323c761b4e89749ad395e8671076a5feb3aea934a556dceff.

## Build from the v26 checkout

Use Linux and CPython 3.12.16. The release was built with SQLite 3.55.0 and zlib 1.4. Set base and sky to absolute paths for the two inputs above. Use new output paths. No mission downloads are required for this build.

```bash
set -e
python parallax/tools/build26.py pinned --baseline "$base"
python parallax/tools/build26.py local-build
cmp pinned/Parallax-v26.html local-build/Parallax-v26.html
cmp pinned/sky.sqlite local-build/sky.sqlite
python parallax/tools/pack26.py "$base" pinned/Parallax-v26.html pinned/sky.sqlite pinned/Sky-research-v26.zip
python research-data/v26/verify26.py pinned/Sky-research-v26.zip pinned/Parallax-v26.html "$sky" pinned/sky.sqlite
python research-data/v26/verify26.py parallax/Parallax-v26.html pinned/Parallax-v26.html
python -m unittest discover -s parallax/tests -v
python parallax/v26/smoke26.py pinned/Parallax-v26.html "$sky"
```

Playwright 1.62 and a headless Chromium executable are needed for smoke26.py. Set PARALLAX_CHROME to the executable. The test uses file URLs and offline contexts. It opens the Field research entry point at 1366 × 900 and 390 × 844 and tests new and legacy interactions plus the local data ZIP. Phone-width emulation does not measure physical phone performance.

The repository includes the ready-to-open viewer and full SQLite at the two versioned paths. The packer uses standard ZIP method 14 for selected entries. It preserves all prior scientific payloads and losslessly recompresses selected deflated members to limit archive size. Use Python's zipfile for extraction. To rebuild the viewer from the research ZIP alone, extract into an empty folder, enter cosmos and run `python make.py`. This writes ../Parallax.html. The archive also contains earlier methods and prior hashes, plus the v26 tables and scripts under v26, numerical evidence under cosmos/assets/evidence26 and images under cosmos/figures26.

Use the exact published bytes when local SQLite or compression runtimes differ. The two-HTML mode of verify26.py compares static code and all decoded payloads. The repository RELEASE.json lists asset sizes, hashes and baseline pins. The research ZIP records hashes in SHA256SUMS.txt. Its separate viewer and original data ZIP are both covered by that manifest.

## Repeat the scientific reduction

Use an empty directory with repo set to the absolute v26 repository root. Tested with Astropy 7.2.0, NumPy 2.3.5, SciPy 1.17.0, PyArrow 26.0.1, asdf 6.0.0, roman_datamodels 1.2.0, gwcs 1.0.4 and Pillow 13.0.0. Provide curl and at least 6 GB of temporary storage. The data phase retrieves about 3.4 GB plus headers and search responses. Verify access rights before downloading. The live search results and remote processing versions can change. Use products.csv to compare exact inputs, including ranges and header hashes, before interpreting discrepancies. Rerun missing downloads after a temporary failure.

```bash
set -e
d="$repo/research-data/v26"
mkdir -p raw out/figures
python "$d/sweep26.py"
python "$d/more26.py"
python "$d/get26.py"
python "$d/cyg26.py"
python "$d/dust26.py"
python "$d/map26.py"
python "$d/peg26.py" "$repo/research-data/v25/evidence25"
python "$d/ifu26.py" "$repo/research-data/v22/research/cosmos/assets/visitor21"
python "$d/join26.py" "$repo/research-data/v25/inventory25"
cmp out/placements.csv "$d/placements.csv"
cmp out/cmd.csv "$d/cmd.csv"
cmp out/apertures.csv "$d/apertures.csv"
```

The last three comparisons isolate the measurements from mutable request headers and retrieval times. The IRSA service returns a temporary link. map26.py resolves it anew. Horizons query responses include generation times and orbit solutions can evolve. plots26.py regenerates the three scientific SVGs from the shipped evidence and spectral extracts in a writable checkout. The original legacy build guide covers v22 only.
