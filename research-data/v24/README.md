# Parallax v24 · What survives a second look?

**Aaron South · 19 December 2026** · [Offline atlas](../../parallax/Parallax-v24.html) · [Figures and exact positions](FIGURES.md) · [Product links and SHA-256](products.csv) · [Release manifest](RELEASE.json)

Open **Parallax-v24.html** locally. Choose **Field research** and select a study. The Antennae opens first. Change the smoothing scale, switch filters or blend the aligned images. The Locate buttons take you to the light-travel map and Explore object returns to the study. The original **Sky-data.zip** still supplies the 414 historical catalogs through **Observations**. The v24 additions are built into the viewer and the research ZIP. The older time controls retain their original dates.

## Research ledger

| Study | Verified result | Limit or next observation |
| --- | --- | --- |
| A Roman dip | A fixed F129 window is 2.07% below the other samples. Three selected detector frames give 3.46% contrast after removing warm pixels. | Candidate only. Repeat at a different detector position. |
| East and west | The east side of NGC 5195 changes from fainter to brighter at 20–40″. A separate program supports a weak infrared contrast. | The sign depends on radius. Obtain matched optical and infrared imaging with a measured PSF before fitting extinction. |
| The Antennae | F158 peak spacing is 66.87″ at σ 1″, about 7.13 kpc in projection. | The adopted distance dominates the physical scale. |
| R136 core | Two arcseconds is only 0.48 pc at the LMC. Just 0–11% of that disk survives the mask. | Short exposures are required for central flux. |
| J0146+4914 | A rising 7.7–18 µm flux density conflicts with a steady Rayleigh–Jeans tail. | Match orbital phase across filters. |
| M74 offset | The target falls beyond the detector. Long-wave structure in the actual image survives the registration test. | Use the spectroscopy for the named target. |
| C26202 | Four F213 PSF measurements have 0.66% relative sample scatter. | Cross-filter aperture differences do not resolve time variability. |
| Release clocks | The Galactic-center coverage query returns exactly the earlier file sets and footprints. | Still waiting for an independent detector epoch. |

### Three clocks and one presentation date

This release presents a snapshot on December 19. The queries use December 12 inclusive through December 20 exclusive UTC, MJD 61386–61394 with no returned endpoint at 61394. [MAST CAOM](https://mast.stsci.edu/portal/Mashup/Clients/Mast/Portal.html) returned **9,536 Roman records** with release timestamps from December 15 12:25:18.998 through December 18 15:05:32.998. They group into 545 distinct exposure prefixes and include darks and non-imaging modes. That is an archive result, not a count of independent celestial visits. Program counts were 6,380 in 1089, 1,824 in 1009, 485 in 1043, 394 in 1027, 256 in 1042 and 197 in 1098.

A separate [Roman search](https://mast.stsci.edu/search/roman/) for WFI_IMAGE on **WFI01 only** returned 2,015 file dates across twelve programs. Of these, 1,561 were acquired in the window, all in the separate acquisition query, with starts December 14 10:34:22.256 through December 18 17:36:15.237. The other 454 are 160 October 24 program 1008 records and 294 December 2–8 program 1085 records. Twenty-eight IDs overlap the pinned v23 500-row file-date sample. Only 505 of the 2,015 match the CAOM release set. This detector slice cannot establish mission completeness. In particular, an absent CAOM match does not mean an unavailable product. Downloaded L2 images demonstrate accessibility. Their exact first public time remains unknown where the release field is empty.

The first C26202 observation began December 15 11:26:59.862, with indexed release at 12:25:19.999. For the December 18 F129 sequence the first exposure began 10:20:23.743, its catalog was created 14:15:49.237235 and indexed release was 14:17:43.992. All times UTC. CAOM's observation release field is the archive indicator of public availability, not a per-file first-download log. File dates and internal product timestamps can differ. [Archive opening](https://archive.stsci.edu/blog/2026/12-Dec/roman-release.html) · [Prompt data and updates](https://roman-docs.stsci.edu/roman-news-hub/roman-data-access-faq).

The same 0.1″ search as v23 at Brick 68 (266.532881°, −28.703762°), Brick 24 (266.534282°, −28.702446°) and B 452 (266.83580°, −28.37667°) yielded 61 file sets, 30 detector records. The latest detector start is 2026-10-20T00:42:18.151 UTC. All IDs and footprint strings match v23, so the stored polygon margins apply. Neither September detector under the Brick skycell covers the candidates. No later indexed detector epoch was found. The differently dated skycell cannot test variability.

Three December 17 program 1400 F158 WFI01 catalogs have 6,937, 7,321 and 6,886 rows. Only 40 and zero pass the subsequent-frame match to the first position list. Dithers and sky coverage matter. This is a control on assumed repetition, not an estimate of survey depth.

Webb returned 45 level-3 imaging rows, 40 seen by v23. Four GO 9294 products and one GO 9365 metadata row extend that inventory. Three other rows for GO 8564 observation 006 have a December 19 22:17 UTC release field later than this review. They were left as metadata, with no claim of availability. The three analyzed GO 8564 observation 002 images were previously cataloged. Their calibrated measurements and coverage check are new. No reprocessing was counted as additional photons.

## Reproduce the measurements

The frozen record contains 69 products representing 65 observation IDs, with 48 Roman catalogs, 14 Roman ASDF detector images and seven MIRI mosaics. The 3,493,507,822 input bytes remain at MAST. [PRODUCTS.sha256](PRODUCTS.sha256) pins the originals. The reduced products include [binned brightness grids](blocks.npz), [sampled measured light curves](curves.csv.gz), [archive inventory](inventory24), [analysis record](evidence24), [SQLite database](sky.sqlite) and [image comparisons](FIGURES.md).

- [series24.py](series24.py) uses reciprocal nearest matches within 0.09″, finite positions and positive flux and error, PSF and warning flags zero, no low two image flag bits, image_flags2 zero and point-like classification. Require a reference neighbor distance over 1.5 in catalog units, at least 37 valid measurements and median PSF S/N above 25. Each star uses zero points from the opposite reference-label parity at S/N above 60. Robust scatter is 1.4826 times median absolute deviation. The two zero-point series differ by 0.021% robust scatter. The 41 exposures span 440.65 min with a 132.34 min maximum start gap. Out of 1,598 qualifying curves, 1,596 have at least five of six points in the fixed window.
- Inject a multiplicative 0.97 into that window after normalization. A depth above 2% recovers 347/482, 467/486 and 628/628 for S/N 25–60, 60–150 and 150+. Unmodified crossings are 65, 2 and 1. These are empirical baseline crossings including possible real variables. The experiment conditions on catalog detection and a known time window. It does not measure blind-search completeness. Requiring all image flags zero leaves no candidate points. [warm24.py](warm24.py) checks the detector separately with a 10×10 fractional aperture grid and a 9–15 pixel local sky annulus. [DQ definitions](https://roman-pipeline.readthedocs.io/en/stable/roman/dq_init/reference_files.html)
- [reduce24.py](reduce24.py) interpolates calibrated images onto local ICRS grids using inverse GWCS or FITS WCS with north up, east left. The grid closure residual is below 0.0001″, a numerical test only. Roman DN/s uses the individual [photometric conversion](https://roman-pipeline.readthedocs.io/en/stable/roman/photom/description.html). Reject nonfinite data and errors, Roman DQ bits 0 and 1 and zero-weight MIRI pixels. [register24.py](register24.py) matches peaks after subtracting 0.65″ from 0.15″ Gaussian smooths beyond the inner 12″, using the top 0.7% and a 0.45″ radius. F062 against F158 in NGC 5195 gives 230 reciprocal peaks versus 49 after a 3″ shift. Median separation is one 0.12″ grid step. F146 gives 1,238 versus 130. Peaks may include shared structure. This is a registration check at the sampled scale.
- [images24.py](images24.py) uses normalized smoothing with over 65% kernel support. Broad smoothing is a sensitivity check, not a full PSF match. Source apertures sum background-subtracted MJy/sr times grid solid angle. No total-flux correction. The 12 sky tests at 6″ radius overlap and sample real background structure. Treat their scatter as descriptive. M74 ranks use every twentieth pixel (2.2″), excluding five columns on both sides for shifted comparisons. The cuts, nominal scale approximations and chosen regions limit inference.
- Each array in `blocks.npz` is a 10×10 block mean of finite registered samples in MJy/sr rounded to 0.001 with at least 65% valid. Discard trailing incomplete blocks. Block (j,i) centers are grid pixels (10j+4.5,10i+4.5). For grid center (RA,Dec), step s arcsec and c=(N−1)/2, east is (c−x)s and north (c−y)s. [Database migration](database24.py) adds tables and joined views including `time_atlas24`, `photometry24` and `curve24`. The inventory arrays follow the column order of roman_release24 (MJD) and wfi01_24 (UTC). [products.csv](products.csv) uses ICRS degrees, Roman detector centers or MIRI cutout centers, and exposure seconds. The grids table holds exact extraction positions.
- The five map entries use adopted distances and Euclidean light times, with Gaia inverse parallax for J0146+4914. No distance was assigned to the F129 candidate. Its measured direction leaves the distance unknown.

In a fresh directory, set `repo` to the absolute checkout path. The full science run used Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, Astropy 7.2.0, ASDF 6.0.0, roman_datamodels 1.2.0, gwcs 1.0.4, PyArrow 26.0.1 and Pillow 13.0.0. Live metadata can evolve. Keep snapshots separate. If a product hash changes, stop and investigate the calibration version.

```bash
set -e
d="$repo/research-data/v24"
bash "$d/fetch24.sh"
for name in reduce images register series warm assemble; do
  python "$d/${name}24.py" "$repo/research-data/v23/evidence23"
done
cmp out/evidence24 "$d/evidence24"
cmp out/inventory24 "$d/inventory24"
```

## Rebuild from pinned files

From the repository root use Python 3.12, with SQLite 3.55.0 and zlib 1.4 for the release run. Download [Sky-research-v23.zip](https://github.com/asouth2008/Parallax-Space-Research/releases/download/parallax-v23-data/Sky-research-v23.zip) and the intact [Sky-data.zip](https://github.com/asouth2008/Parallax-Space-Research/releases/download/parallax-v23-data/Sky-data.zip) outside the repository. Set `base` and `sky` to their absolute paths. The v23 archive SHA-256 is `f1a9fe5ac8fcb906e59e8f78f1e9acbf782c0e300018e45483eb84035e8c1a47`. Inputs and output names must be separate.

```bash
set -e
python parallax/tools/build24.py build-v24 --baseline "$base"
python parallax/tools/pack24.py "$base" build-v24/Parallax-v24.html build-v24/sky.sqlite build-v24/Sky-research-v24.zip
python research-data/v24/verify24.py build-v24/Sky-research-v24.zip build-v24/Parallax-v24.html "$sky" build-v24/sky.sqlite
python research-data/v24/verify24.py parallax/Parallax-v24.html build-v24/Parallax-v24.html
python parallax/v24/smoke24.py build-v24/Parallax-v24.html "$sky"
```

The last command requires Playwright Chromium. Set PARALLAX_CHROME to an installed executable if necessary. Without --baseline a full checkout uses the original v22 assets plus the pinned v23 evidence and database. To rebuild just the standalone viewer from the extracted research ZIP run `cd cosmos && python make.py`. The output is ../Parallax.html. For other compression runtimes compare static code and all decoded payloads with the two-viewer verify command. Publish the pinned bytes. To repack exactly from the checkout, supply the committed v24 HTML and database directly to pack24.py. Keep the previous ZIP intact. The archive records the previous hashes under v23-previous.

## Sources and use

Parallax by Aaron South. The project code remains under Apache 2.0. [Source policy](../SOURCES.md) · [MAST acknowledgements](https://archive.stsci.edu/publishing/mission-acknowledgements) · [Attribution guidance](https://archive.stsci.edu/publishing/data-attributions) · [Webb citations](https://jwst-docs.stsci.edu/accessing-jwst-data/citing-jwst-data).

Based on observations from the Nancy Grace Roman Space Telescope and the NASA/ESA/CSA James Webb Space Telescope obtained from MAST at the Space Telescope Science Institute. Roman WFI credit NASA, STScI and Caltech/IPAC. Webb MIRI GO 9294 and GO 8564 credit NASA, ESA, CSA, STScI and the observing teams. This work uses data from ESA’s Gaia mission processed by the Gaia Data Processing and Analysis Consortium (DPAC). Funding for DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement. Source terms remain with their providers. The new images are derived scientific visualizations. Raw mission products are fetched by ID. Previous programs, credits, third-party licenses and release history remain in place.
