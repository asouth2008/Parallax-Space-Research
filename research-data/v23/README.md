# Parallax v23 · How much of a change survives?

Aaron South · 19 December 2026 · Exploratory measurements and predictions

Open **Parallax-v23.html** locally and select **Field research**. The six new studies are Roman controls, MZS-1, Quasar color, Star at the edge, Barnard’s path and Perihelion. The light-travel map links to MZS-1 and J0100+2802. The legacy atlas retains its 12 December reference date. **Observations** still reads the original Sky-data.zip with all 414 catalogs and 10,845,215 detections. Keep that file intact.

## Research ledger

**Roman · a control for the Brick.** In four distinct WFI01 F213 exposures of an LMC field near ICRS 80.15°, −69.11°, the last sample often looks fainter even across a few minutes. Program 1008 acquired these on 24 Oct 2026 from 06:00:10.244 to 06:05:26.009 UTC, each with 66.41188 s effective exposure. The image and catalog file dates are 14 Dec. No independent first-publication date is inferred. A bounded scan of 500 WFI_IMAGE file-date matches was entirely this program. It is a sample, not a census of December Roman data.

The four catalogs (281,709 rows) give 59,083 mutual nearest matches within 0.09″ in each exposure relative to the first. Require zero warning, image, image2 and PSF flags, a point classification, PSF S/N ≥30 and positive 0.2″ and 0.4″ aperture fluxes in every visit. This leaves 6,785 complete cases. The 95th percentile offset is 0.036″. Split by the parity of the first catalog label, derive median relative frame factors on the opposite half and rotate the held-out visit. A negative 5% residual means the test flux is at most 95% of the other three visits’ median.

| Median PSF S/N 30 to below 100 | Nearest <0.65″, 1460 stars | Nearest >1.2″, 1049 stars |
|---|---:|---:|
| Last visit down ≥5%, 0.4″ aperture | 206 | 77 |
| Last visit down ≥5%, 0.2″ aperture | 139 | 61 |
| Last visit down ≥5%, PSF | 69 | 39 |
| Last visit down ≥14%, 0.4″ aperture | 26 | 0 |
| Last visit down ≥14%, PSF | 0 | 0 |

Independent check using **unscaled** last-to-median ratios weighted to the isolated S/N distribution in bins of five gives 12.38% ±0.86 vs 6.96% ±0.77 for the 0.4″ aperture and 3.75% ±0.46 vs 3.91% ±0.59 for PSF fits. Errors are conditional binomial standard errors in percentage points with fixed weights. Correlated detector errors, incomplete samples and real variables can affect both groups. The crowded aperture tail persists on rotating the trial exposure (198–218 cases). This is a warning about neighbor sensitivity. It cannot supply an individual false-alarm probability for the Galactic center. Derived relative light curves are in relative23.csv. Per row, divide each method’s four nJy values by that method’s median. The group separation is the minimum over the four visits.

**Galactic center · no independent late exposure verified.** Repeated the [MAST WFI search](https://mast.stsci.edu/search/docs/?urls.primaryName=roman_wfi_api) with a 0.1″ radius and convex polygon checks at Brick 68 (266.532881°, −28.703762°), Brick 24 (266.534282°, −28.702446°) and B 452 (266.83580°, −28.37667°). All coordinates here are ICRS. The 61 indexed records include 30 detector exposures in program 1054, all 7–20 Oct. F213 has two Oct 8 exposures and one Oct 19 exposure per field. The two WFI15 members of the [September skycell](https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/r01054_p_v01002001003006_267m27x50y33_f213_asn.json) miss the Brick by about 109″. The earlier 180″ expanded query supplied those polygons. The late F213 Brick positions are roughly 33″ and 32″ inside the Oct 19 WFI11 footprint. This tests geometry, not the local mask or depth. The revised archive check cannot exclude future ingestion. B 452’s v22 Webb data still show comparable same-day scatter. **Next test** is a new Roman F213 visit covering both Brick sources with several dithers. Blind the result until comparison stars, detector masks, neighbor positions, fitted and aperture estimators are frozen. Retain both candidates.

**Small Magellanic Cloud · an elongated patch.** [ESA/Webb’s comparison](https://esawebb.org/images/comparisons/potm2612/) was released 18 Dec 2026. GO 2662 NIRCam imaging dates to 24 Apr 2023, MIRI to 20 Jul 2023. The near-IR crop also lists MIRI 10 µm. The five MIRI products used here have MAST release dates of 21 Jul 2024 and file dates of 15 Oct 2026. The published orange patch in the cavity corresponds to candidate MZS-1. The display colors have no role in the measurements.

Center on the [published position](https://arxiv.org/abs/2509.09617) (22.3495707°, −73.5541959°). Reproject SCI by WCS to a common 0.11″ grid. Keep finite samples with positive weight and finite error, smooth with Gaussian kernels to approximate 1.0″ and 1.5″ resolution, and require ≥99.5% valid kernel weight. Compare the median inside radii 2″, 3″, 4″ to the median of eight 45° sector medians at 6–10″. At 3″ and 1″ resolution, excesses at 7.7, 10, 11.3, 15 and 25.5 µm are **0.03, 0.32, 0.27, 2.31 and 9.80 MJy/sr**. With individual backgrounds the last two span 2.05–2.40 and 8.77–10.27. These ranges are sensitivity tests. Negative mosaic zero levels preclude interpreting raw intensity ratios as colors. The separate [cluster center](https://arxiv.org/abs/2612.26743) at (22.3633154°, −73.5618594°) is included for comparison.

At 1.5″ resolution, positive residuals inside 4″ give second-moment major/minor ratios 1.24 and 1.21 and position angles 73.6° and 70.5° east of north at 15 and 25.5 µm. The axes agree within about 3°. At 3″ the ratios shrink to 1.16 and 1.14. The quasar comparison gives 1.08 and 1.05 in other filters and cannot replace a local empirical PSF. Nearby sources, gradients and real PSF wings affect the shape. At an assumed 62 kpc the 3″ aperture radius is 0.90 pc. No inference of individual members or line-of-sight depth.

**Deep field · J0100+2802.** [Program 6827](https://www.stsci.edu/jwst-program-info/download/jwst/pdf/6827/) integrates data acquired 4–18 Dec 2025, processed 26 Sep 2026, released 19 Dec 2026. MIRI F1280W and F1800W share target (15.0542333°, +28.0405°). At 0.85″ approximate matched FWHM, summing background-subtracted intensity times grid solid angle in 2.5″ gives **0.717 and 1.135 mJy**. The ratio is 1.584, spanning 1.565–1.588 over native, 0.85″ and 1.1″ grids and radii 1.2–3.5″. Twelve comparison apertures at 16″ give robust scatter 0.0026 and 0.0078 mJy using 1.4826 × MAD. Each uses its own 4.5–7″ annulus. These omit absolute calibration, color corrections, full PSF corrections and confusion. At [z = 6.327](https://arxiv.org/abs/1606.09634) these bands sample rest wavelengths near 1.75 and 2.46 µm. Planck18 gives 5.66 proper kpc per arcsec and 8.56 Gpc comoving distance. The aperture can include host light. Neither a variability test nor a decomposition of the source.

**Calibration field · a failure mode.** [Program 12537](https://www.stsci.edu/jwst-program-info/download/jwst/pdf/12537/) observed C26202 (53.1370324°, −27.8634377°) across 13–14 Dec 2026. The products were created and released on Dec 14. At 0.28″ the F410M SUB160 and SUB640 sums agree within 1%. At 1″, 66.1% of nominal area survives in SUB160 and the sum is 7.6% lower. F210M retains the full aperture and differs by about 1.2%. Centroids use positive local weights within three pixels of the target, circular areas use 12×12 subpixel sampling and a 1.3–2.0″ sky annulus. The missing area is mostly in the wings and the sky annulus also clips. No claim of stellar fading.

**Nearby stars · the observer matters.** [Gaia DR3](https://www.cosmos.esa.int/web/gaia/data-release-3) gives 1,218 entries in the 0.070° cone about Barnard’s star at J2016.0. Screen Julian years 2027–2038 for projected approaches within 4″ by linear motion, then include perspective and Earth’s barycentric position for six pairs. For source 4472836292758713216 versus 4472832130942575872, the modeled closest gap on 27 Sep 2035 TT is **350 mas** versus 894 mas for a barycentric observer. Setting radial speeds to zero gives 365 mas. Astropy space-motion propagation at the fitted instant agrees to 0.002 mas. Varying the two parallaxes, proper motions and radial speeds independently in 4,096 trials gives 349.34–350.76 mas (16th–84th percentiles at that instant). The interval omits positional errors, covariance, acceleration and gravitational deflection. Missing motions (124 sources) or speeds default to zero and negative parallaxes to zero for the initial screen. Verify with future astrometry before planning an observation. This is a projected alignment only.

**Solar System · a timed prediction.** Hourly geometric Sun-centered [Horizons](https://ssd.jpl.nasa.gov/horizons/) DE441 vectors for bodies 399 and 3, 1–8 Jan 2027 TDB. Spline the dot product of position and velocity and solve for the zero. Earth reaches **147,104,592 km at 02:32:43 UTC on Jan 3**. The Earth–Moon barycenter reaches 147,101,213 km at 02:32:32 on Jan 4. Six-hour sampling shifts the Earth solution by under 0.001 s. [ERFA epv00](https://github.com/liberfa/erfa/blob/master/src/epv00.c) differs by +0.29 s. This checks a different approximation with historical JPL ties, not an independent observation. UTC assumes the installed leap-second table.

## Reproduction and access

The [public v22 inputs](https://github.com/asouth2008/Parallax-Space-Research/releases/tag/parallax-v22-data) are immutable. Public directory research-data/v23 adds the database, light curves, analysis source and evidence. Combine it with the unchanged v22 tree and the viewer overlays in parallax/v23. No database or catalog network fetch is necessary to view the HTML.

From the repository root (tested with CPython 3.12.16 on Linux), choose an unused output directory.

```sh
python3 -m unittest discover -s parallax/tests -v
python3 parallax/tools/build23.py build23
python3 parallax/tools/rebuild_sky_data.py build23/Sky-data.zip
python3 parallax/tools/pack23.py /path/to/v22/Sky-research.zip build23/Parallax-v23.html build23/sky.sqlite build23/Sky-research-v23.zip
python3 parallax/v23/smoke23.py build23/Parallax-v23.html build23/Sky-data.zip
```

The builder also takes `--baseline /path/to/v22/Sky-research.zip`. The smoke test requires Playwright and Chromium (use PARALLAX_CHROME for a local headless executable). The packer reuses compressed v22 streams. New SQLite and ZIP bytes may depend on the runtime. Use the published release bytes for exact identities. Keep build directories outside tracked paths.

With only the new download, extract Sky-research-v23.zip with Python zipfile or 7-Zip, then run `cd cosmos && python3 make.py` to regenerate Parallax.html one level up. Its contents correspond to Parallax-v23.html. The included sky.sqlite is ready for use. To rebuild it without the legacy science dependencies, copy the *original* v22 sky.sqlite to a fresh path, then from the v23 archive root run `python3 v23/database23.py /path/to/fresh-copy.sqlite cosmos/assets/evidence23`. Never apply the migration to the original. The older database.py entry point also invokes the migration after rebuilding the legacy tables. The prior release guide and hashes remain under v22/. In the archive root, with the two external artifacts Parallax-v23.html and Sky-data.zip alongside the contents, use `sha256sum -c SHA256SUMS.txt`.

### Evidence and full science replay

Read evidence23 as UTF-8 JSON (cosmos/assets/evidence23 in the ZIP). It holds the 40 JWST level-3 image query rows for MJD 61387–61394, the Roman query and footprints, source URLs, ICRS positions, times, raw product digests, model samples, per-trial results and 75×75 derived display grids. Instrument units, date fields and IDs are available in products23 and roman_catalogs23. Webb DATE is the FITS creation field, DATE-BEG and DATE-END bound the exposures, and MAST t_obs_release is a distinct availability field. MAST timestamps use UTC. The Roman file-date query was limited to its first 500 results. Only selected records were analyzed. Data access was on 19 Dec 2026. This is not an exhaustive archive search.

The calibrated Webb files are JWST pipeline 3.0.0 / jwst_1584.pmap. The Roman catalogs are romancal 1.2.0 / roman_0104.pmap. WCS registration and approximate Gaussian matching are sensitivity tests. No full empirical convolution or absolute recalibration was performed. For quasar and NGC 602 data the science arrays are in MJy/sr. Display maps encode binned relative intensity with independent stretches. They do not supply quantitative fluxes.

For an independent data reduction use an empty scratch directory, curl and Bash, Python 3.12, NumPy 2.3.5, SciPy 1.17.0, Astropy 7.2.0, pyerfa 2.0.1.5, pandas and PyArrow 26.0.1. Set R to the absolute path of research-data/v23 from the repo or v23 from the extracted ZIP. The queries are live and may change. Compare product SHA-256 values before treating a replay as the same reduction. MAST may replace products and return different metadata or request timestamps. For a slow or unavailable JWST download use the same product ID with [MAST Search](https://mast.stsci.edu/search/docs/?urls.primaryName=jwst_api), GET /search/jwst/api/v0.1/retrieve_product?product_name=FILE_i2d.fits, saving to raw/FILE.fits. Original telescope files are not republished.

```sh
bash "$R/fetch23.sh"
python3 "$R/measure23.py"
python3 "$R/roman23.py"
python3 "$R/shapes23.py"
python3 "$R/assemble23.py"
```

Query **time_atlas23** for the linked 10,844 directions, **measurements23** for 96 Webb trials, **morphology23** for 36 shape measurements, **repeatability23**, **sensitivity23** and **sn_bins23** for Roman controls, **roman_fields23** for the footprint audit and **alignments23**, **stellar_control23** and **perihelia23** for the predictions. Earlier views and tables remain available.

### Credit and terms

Original project and code by Aaron South, Apache 2.0. See LICENSE, NOTICE and SOURCES.md. Third-party material retains its own terms. This work uses NASA/ESA/CSA James Webb Space Telescope and NASA Nancy Grace Roman Space Telescope observations obtained through the Mikulski Archive for Space Telescopes at STScI, operated by AURA for NASA. [MAST acknowledgements](https://archive.stsci.edu/publishing/mission-acknowledgements) · [archive attribution](https://archive.stsci.edu/publishing/data-attributions). The ESA/Webb public images are linked, not republished. This work uses data from ESA’s Gaia mission processed by the Gaia Data Processing and Analysis Consortium (DPAC). Funding for DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement. Ephemerides from NASA/JPL Horizons. The source list in evidence23 includes the exact Horizons and Gaia requests, papers and source records. No endorsement is implied.
