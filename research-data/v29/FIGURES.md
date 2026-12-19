# Read the measurements in the sky

Aaron South · Parallax v29 · [Research ledger](README.md) · [Rebuild](REBUILD.md) · [Primary files](products.csv)

## A spin needs two kinds of evidence

![H II and planetary nebula velocities relative to the M31 center](figures/flow.jpg)

**Flow → Spin → Mass → Orbit.** M31 at ICRS 10.68471°, +41.26875°. [Measured points](tracers.csv) → [velocity checks](rotation29.csv) → [perspective](perspective.csv) → [pole versus orbit](poles.csv) → [forces](forces.csv). The static plot uses 785 kpc. Strong rings in Explore mark 10 kpc intervals in the reference disk. The projected marks remain fixed when you reverse depth. The 3D deprojection assigns the marks to a common idealized plane. That assumption is particularly uncertain for the older and hotter population.

Merrett et al. (2006), Sanders et al. (2012), CDS VizieR, Corbelli et al. (2010), Dalcanton et al. (PHAT XX). See the [ledger](README.md) for original tables and papers.

## A repeat at the same pixels

![Two days of F129 flux and a template carried from the first day](figures/phase.jpg)

**Pulse → UTC → Phase → Double period.** Compare the gold line with the observations at 136.35380362°, −70.06509319°. The first-day clock extrapolates across gaps, including periods with no photons in the retrieval. Amplitude and phase are frozen on day two. A separate constant offset is removed each day. [Flux and predictions](phase.csv) · [apertures](estimates.csv) · [comparison series](control29.npz) · [frequency and detector tests](alias29.py). Credit NASA Nancy Grace Roman Space Telescope, program 1098 team, WFI01 F129, STScI and Caltech/IPAC. Catalogs at MAST via [training IDs](train.json) and [test IDs](control29.json).

## M51 and a matched dust lane

| Roman WFI02 · Dec 16, 2026 | Webb NIRCam and MIRI · June 2023 |
|---|---|
| ![Roman F213 F158 F062](figures/mR.jpg) | ![Webb F770W F335M F115W](figures/mW.jpg) |

**Images → M51.** The ring at 202.467038°, +47.201333° marks the largest sum of the two radial residuals in the analysis grid. This is a selected illustration. The comparison uses the entire eligible grid. [1,159 positions](lanes.csv) → [image29.py](image29.py) → [calibrated files, filters and hashes](products.csv). The ICRS center 202.469°, +47.195° is in NGC 5194, south of the v24 NGC 5195 study. It is not the coarse galaxy catalog centroid. The inherited volume:727 distance of 8.40 Mpc puts 1″ at 40.7 pc. No precise pair separation or tidal connection is derived from this view.

* Red/green/blue are nominal wavelengths in microns in the listed order. Independent asinh display stretches, north up and east left. Every square is about 56″. Dark and artificial-color holes include rejected Roman pixels and the bright nucleus. They are not physical cavities.
* **Numeric check on calibrated inputs.** Use a 701×701 local ICRS grid at 0.08″ per pixel. [Roman CAL](cut29.py) uses inverse GWCS splines, bilinear counts times the product MJy/sr conversion, rejection of nonfinite or low-two-bit flagged pixels and nearest DQ=0. [Webb i2d](webb29.py) uses finite SCI values in MJy/sr and [bilinear FITS WCS](planes29.py). No WHT or empirical PSF fit. Use Gaussian kernels σ=0.256″ on both maps normalized over valid pixels with support >79%. This reduces PSF differences without making the PSFs identical. Sample every 1.2″ at radii 4–24″, subtract 2″ annular medians of ln(F158/F062) and ln(F770W). Spearman ρ=0.426, falling to 0.375 at twice the smoothing width. Quarter turns give −0.105, 0.153 and −0.053. Displacing F770W by 0.24″ gives 0.401–0.408 and by 2″ gives 0.109–0.166. Neighboring samples correlate. Do not treat 1,159 as the number of independent clouds. A stellar population gradient, background choice, astrometric offsets or emission features can contribute. A color association alone cannot separate extinction from changes in the emitting population.
* Roman 1089, r0108906044001001001 / 2001 / 3001, exposure 0003, WFI02 F062, F158 and F213. [First CAL file](https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/r0108906044001001001_0003_wfi02_f062_cal.asdf). Acquired 05:28:09.572–06:08:51.406 UTC with gaps, processed 11:25–11:31, roman_0104.pmap. [Webb 1783](https://www.stsci.edu/jwst-program-info/program/?program=1783) observations 003 and 007 were acquired June 8–14 2023, released June 2024. [3435](https://www.stsci.edu/jwst-program-info/program/?program=3435) adds F182M/F210M on June 1 2024 with partial local coverage. We inspected all 12 registered bands. The epochs differ in filter and angular response. No time variability is inferred.

## A much closer field

| NGC 604 · 3.35, 2.00, 1.87 µm | Same grid · 11.3, 7.7, 3.35 µm |
|---|---|
| ![Webb NIRCam view of NGC 604](figures/nW.jpg) | ![Webb infrared cavity rim](figures/nI.jpg) |

**Images → NGC 604.** Center mark 23.640000°, +30.785000°. The star-rich interior and the bright mid-infrared rim trace different components. At the group:52 M33 distance 809 kpc this frame spans ≈220 pc. The rim does not establish expansion, depth or a common formation epoch. Black at the boundary includes missing MIRI coverage. [GO 6555](https://www.stsci.edu/jwst-program-info/program/?program=6555), observations 001 and 002, Jan 26–28 2024, released March 9, reprocessed in 2026.

## Two December releases with very different clocks

| M33 off field · F2100W / F1000W / F770W | J0100+2802 · F1800W / F1280W / F1280W |
|---|---|
| ![MIRI background field](figures/bW.jpg) | ![Quasar direction and diffraction](figures/qW.jpg) |

**Images → M33 off / Quasar.** The circles are field centers. [9622](https://www.stsci.edu/jwst-program-info/program/?program=9622) observation 008, 24.132962°, +30.563225°, observed Dec 18 2026 08:59–09:40 UTC, CAOM observation release 16:51:27.988. Compact objects in two shorter bands sit over a broad gradient, especially strong at 21 µm. This background pointing supplies no membership. [6827](https://www.stsci.edu/jwst-program-info/program/?program=6827) observation 001, 15.054233°, +28.040500°, spans Dec 4–18 **2025**, processed Sept 26 2026, observation release Dec 19 2026 01:33:15.997 UTC. Bright central diffraction and detector structure limit companion interpretation. The two-color render repeats the short band.

**Data and credit.** NASA Roman, STScI, Caltech/IPAC and program 1089 for mR. NASA/ESA/CSA James Webb Space Telescope, STScI and programs 1783 (mW), 3435 (partial-field check), 6555 (nW, nI), 9622 (bW) and 6827 (qW). Original science visualizations by Parallax from public MAST measurements, no outreach composites. [MAST](https://mast.stsci.edu/) · [STScI usage guidance](https://www.stsci.edu/contents/terms-and-conditions) · [project terms](../SOURCES.md).

**Survey boundary.** The [queries](fetch29.py) and [response summaries](inventory29) separate WFI09 starts Dec 12–19 (1,710 rows) from file dates (2,242), plus [48 Webb L3 image release rows](webb.csv). WFI09 is a sampling detector, not the whole focal plane. The multi-position Roman result returned 2,000 rows. We checked the selected time series with a dedicated WFI01 program 1098 search (190 rows, all present). The 0.72″ CAOM center searches returned zero L3 images at the chosen M31/M32/NGC 205 positions. This does not exclude offset pointings, other calibrations or catalog omissions. These checks establish access by Dec 19 for the products used here. A processing timestamp is not a first-public date.
