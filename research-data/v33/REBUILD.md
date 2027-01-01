# Rebuild v33 · Aaron South

Base [parallax-v32-data](https://github.com/asouth2008/Parallax-Space-Research/releases/tag/parallax-v32-data), commit 7111759552a9bd9cfd19013e6ff58404c72c15b241385deb6984bc2998cc883e. Use clean directories and original line endings. SHA-256 pins follow.

```text
767348f92bf98551e56f205ba55029e43c4365fcf1e2f3ed5635a0dc324771c7  Parallax-v32.html
5c2a77de328c3ddb8f83e05846ba642617a5fadcd5ec1699d1e8eab9c4579cc8  Parallax-v32.sqlite
ff76e2f2a1f0bdca8bd41f373373621b29603af8d5ea49e04b9fcd9d8bd58f77  Sky-research-v32.zip
0d30d28771bd310da0088288b7a0bdf9febda077286838a1626e55c358c0e4c1  Sky-data.zip
```

## Public repository

From the repo root on Linux, CPython 3.12.16 with zlib, bz2, SQLite and liblzma. Keep the ZIP input immutable. Native build uses the prior tracked database parts. The alternate build extracts that same baseline from the ZIP. Use staging space outside Git. Native blob ceiling 104857600 bytes. Both versions keep complete rejoinable databases, and the released v33 database is also in the archive.

```sh
export PYTHONDONTWRITEBYTECODE=1
python3 research-data/v33/join33.py ../Parallax-v33.sqlite
python3 parallax/tools/build33.py ../build33
python3 parallax/tools/build33.py ../replay33 --baseline ../Sky-research-v32.zip
cmp ../build33/sky.sqlite ../Parallax-v33.sqlite
cmp ../replay33/sky.sqlite ../Parallax-v33.sqlite
cmp ../build33/Parallax-v33.html parallax/Parallax-v33.html
cmp ../replay33/Parallax-v33.html parallax/Parallax-v33.html
python3 parallax/tools/pack33.py ../Sky-research-v32.zip parallax/Parallax-v33.html ../Parallax-v33.sqlite ../Sky-research-v33.zip
python3 research-data/v33/verify33.py ../Sky-research-v33.zip parallax/Parallax-v33.html ../Sky-data.zip ../Parallax-v33.sqlite
python3 research-data/v33/replay33.py
python3 -m unittest discover -s parallax/tests -v
python3 parallax/v33/smoke33.py parallax/Parallax-v33.html ../Sky-data.zip
```

Smoke uses Python Playwright and Chromium, with PARALLAX_CHROME optionally set to its executable. Set PARALLAX_CAPTURE=yes for screenshots. The replay requires NumPy. Compare against [release checksums](RELEASE.json). A different compressor can change file bytes. For an independently built HTML use verify33.py with just two HTML paths to check all decoded payloads and static code. Keep exact release bytes for publication.

## Extracted research ZIP

Use Python zipfile to support LZMA. From the unpacked directory run `(cd cosmos && python3 make.py)` and `python3 v33/replay33.py`. Compare the resulting Parallax.html to the published viewer. SHA256SUMS.txt covers the payloads and two external siblings. The packer carries forward previous checksums, versions of changed source and all earlier measurements. It losslessly recodes selected existing streams listed in recode.txt using LZMA, plus legacy FITS deltas and four CSV streams using bzip2. The prior public release pins the complete prior SQLite and previous ZIP.

## From primary data

The exact viewer and database rebuild above uses the frozen measurements. For a new source replay work in an empty scratch folder. Extract the pinned v32 ZIP into base/extract. Copy the v33 scripts from this release as v33. Install numpy, scipy, astropy 7.2, asdf 6, gwcs, lz4, pyarrow and Pillow. Network access, curl and several GB of scratch are required.

```sh
mkdir -p raw out/figures
export PYTHONPATH="$PWD/v33:$PWD/base/extract/v32:$PWD/base/extract/v31:$PWD/base/extract/v30:$PWD/base/extract/v29"
export OPENBLAS_NUM_THREADS=1
for x in fetch images extra radio look rays dragon rim series stamp swap control compact record
do
  python3 "v33/${x}33.py" || exit 1
done
```

Check the 227 IDs and hashes in series.csv. Compare products.csv, where SCI and WHT tuples give byte start, exclusive stop and hash. Archive searches and calibration can change. Some optional probe URLs may fail. Assess fresh records against the frozen counts before use. Record33 may include multiple centers for the same calibrated file. Never treat reprocessing as a second exposure. Computation scripts do not publish.
