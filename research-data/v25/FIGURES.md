# Parallax v25 · Follow the evidence

Aaron South · December 19, 2026 · [Offline viewer](../../parallax/Parallax-v25.html) · [Methods](README.md) · [Photometry table](photometry.csv) · [Product IDs, dates, checksums and public downloads](products.csv)

Select **Field research**. The first two studies use exact ICRS target markers, a blink button and a blend slider. Each image below spans 8.91″, north up and east left. The target is at the center. Timing records and raw data links appear in the expandable Evidence sections. In the ZIP, see `cosmos/figures25`, `cosmos/assets/evidence25`, `v25` and the root database.

## Two objects in the NGC 1433 field

**AT 2026anyj** · 55.566163°, −47.218395° · Roman program 1089

| November 5 | November 16 | December 15 | November 16 minus November 5 |
| --- | --- | --- | --- |
| ![Before](figures/AF158early.jpg) | ![November](figures/AF158middle.jpg) | ![December](figures/AF158late.jpg) | ![Gained light shown in amber](figures/AF158middlediff.jpg) |

The [discovery report](https://www.wis-tns.org/object/2026anyj/discovery-cert) by Phuong M. Cao, Anna Cao and Alex Cao was received December 18 at 00:15:47 UTC. The team reported November observations, with a corrected F158 gain of 488.3 ± 98.0 nJy. We used separately reduced subsets of those epochs and a December 15 sequence. Only the later photons extend the baseline. The table gives changes in fixed 0.20″ apertures, without aperture corrections, and robust scatter at offset positions.

| Band | Early, middle, late frames | November gain (nJy) | December minus middle (nJy) | December minus early (nJy) |
| --- | --- | ---: | ---: | ---: |
| F106 | 2, 4, 3 | +576 ± 46 | −463 ± 47 | +113 ± 51 |
| F158 | 3, 6, 3 | +313 ± 44 | −242 ± 46 | +71 ± 46 |
| F184 | 2, 4, 3 | +252 ± 59 | −143 ± 65 | +109 ± 79 |

The early epoch is November 5. Middle is November 16 for F158 and F184 and November 17 for F106. The two middle F158 detectors give 377 and 314 nJy separately. At 0.30″ the F158 fall is 323 ± 71 nJy. Moving the sky annulus gives a 248 nJy fall at 0.20″. Smoothing both stacks reduces its amplitude to 163 nJy. None of 108 field controls has as extreme a change at 0.20″. F184 is weaker and the December residual depends on aperture and background. A decline is supported, with no secure measurement of a lingering source. Host membership, the peak date and physical classification remain open.

[December F158 exposure](https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/r0108906046001001001_0001_wfi02_f158_cal.asdf) · [Detector extraction](cut25.py) · [Photometry](measure25.py) · SQLite `changes25`, `bands25`, `roman25`

**SN 2026ahvu** · 55.48129583°, −47.22760833° · [Webb 16613](https://www.stsci.edu/jwst-program-info/program/?program=16613)

The December 8 NIRSpec position is **210.13″** from AT 2026anyj. The G140M/G235M overlap gives a median flux-density ratio 1.017 and robust scatter 0.021 across 193 samples. The G235M/G395M comparison gives 1.040 and 0.098 over 162 samples. These are calibration checks on [SN 2026ahvu](https://arxiv.org/abs/2612.16661). Its spectrum cannot classify AT 2026anyj. Differing slit losses, noise and sampling can affect the joins. No common physical separation is inferred.

[Three spectra and grating joins](spectra.npz) · [Integration and overlap code](sky25.py) · SQLite `joins25`, `continuum25`

## An apparent rise near a bright star

**AT 2026aobq** · 264.343789°, +73.128312° · Roman program 1084

| November 7 | December 1 | December 7 | December 7 minus November 7 |
| --- | --- | --- | --- |
| ![Early field](figures/BF158early.jpg) | ![December 1](figures/BF158middle.jpg) | ![December 7](figures/BF158late.jpg) | ![Diffraction structure changes with pointing](figures/BF158latediff.jpg) |

An archival test of [Cao, Cao and Cao’s report](https://www.wis-tns.org/object/2026aobq) and [AstroNote 2026-393](https://www.wis-tns.org/astronotes/astronote/2026-393). The team reported corrected F158 measurements of 102.0 ± 16.5 and 174.1 ± 15.1 nJy in December. Our four-frame medians on WFI01, WFI01 and WFI03 give −11.0, 63.7 and 123.0 nJy inside 0.20″. At 0.30″ these become −29.1, 102.3 and 168.2 nJy. The early negative measurement is compatible with a small local background error.

The last step is +59.3 nJy with field scatter 11.8 nJy. Near the star's diffraction pattern, 11 of 108 offsets show at least as large an absolute residual relative to their median. The equal-distance ring around the star gives 14.8 nJy scatter. At 0.30″ the corresponding scatters are 22.8 and 31.5 nJy. These tails argue against interpreting flux divided by MAD as a Gaussian detection significance. All four November cores include a warm flag. One December 7 frame has a nonzero bad-pixel flag. Three clean-core December 1 detector apertures at 0.30″ give 79–130 nJy and the three clean December 7 cores give 159–188 nJy. Removing every flagged aperture pixel gives 52–103 versus 159–188 nJy for those same frames after pixel masking. The direction agrees with the report, without a post-report epoch or secure classification.

[December 7 WFI03](https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/r0108414003001001005_0001_wfi03_f158_cal.asdf) · [Control samples](controls.json) · [Cropped numerical data](stamps.npz) · [Methods](measure25.py)

## One sky position on three detectors

**F129 candidate** · 136.35380362°, −70.06509319° · programs 1097 and 1098

![Relative fluxes in four Roman sequences](figures/detectors.svg)

All 41 F129 records were used in v24. The earlier search adds 42 catalogs on other detectors within 0.030″ of the candidate. The six-sample windows move only across adjacent intervals at most six minutes apart. Every comparison source is allowed to choose its deepest eligible window too.

| UTC date | Detector and band | Frames | Windows | Deepest deficit | Controls at least as deep |
| --- | --- | ---: | ---: | ---: | ---: |
| Dec 18 | WFI01 F129 | 41 | 25 | 2.077% | 0/627 |
| Dec 4 | WFI05 F158 | 12 | 7 | 1.367% | 0/304 |
| Dec 4 | WFI05 F184 | 12 | 2 | 1.289% | 1/318 |
| Dec 5 | WFI08 F184 | 17 | 8 | 1.725% | 0/279 |

One F106 detection on December 5 adds positional coverage only. The F129 maximum starts at 14:26:15.642 UTC, one exposure before the v24 test. It changes the 2.074% depth only slightly. A separate set of 243 controls within 25% of the candidate S/N also has no larger maximum. Empirical ranks with a plus-one correction are 1/628, 1/305, 2/319 and 1/280. Those ranks account for moving the window within each series. They do not remove the original search over many stars, filters and methods. The F129 field selected the candidate. A conservative 628-star Bonferroni adjustment of that rank caps at one. Treat the earlier series as follow-up and do not multiply ranks across correlated tests.

The independent **WFI08** detector check compares frames 0099 and 0100 with 0108 and 0110. A 0.30″ aperture rises from mean 13,345 to 13,809 nJy, a 3.36% deficit relative to the brighter pair. The result stays at 3.36% with all flagged pixels removed and ranges from 3.06 to 3.48% at 0.44″ and 0.20″. The nearest warm pixel is more than ten pixels away. The analogous WFI05 check gives 1.24%. These after-selection contrasts differ from the six-point statistic. The change follows the sky position across hardware, which weakens the single warm-pixel explanation. A blend, correlated systematics or intrinsic modulation remain possible. There is still no independent F129 epoch, measured period or established transit.

[WFI08 early frame](https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/r0109702013001001001_0099_wfi08_f184_cal.asdf) · [Control maxima inputs](windows.npz) · [Light-curve code](pulse25.py) · SQLite `pulse_curves25`, `pulse_window25`, `pulse_groups25`, `pulse_pairs25`

## Pegasus W

![Matched NIRCam field with F115W blue and F277W orange](figures/pegcolor.jpg)

**ICRS 358.312428°, +22.102411°** · [Webb program 7196](https://www.stsci.edu/jwst-program-info/program/?program=7196) · [Hubble distance](https://arxiv.org/abs/2301.04157)

A 0.09″ reciprocal match gives 599 pairs across the products, against zero and one after opposite 2″ shifts. In the central 120″ field, 38 finite-color pairs are inside 30″ and 38 in the surrounding 30–60″ annulus. Scaling for area leaves an excess of **25.3 ± 6.5** under a simple Poisson model. Matching at 0.05″ or 0.15″ gives 23.3 or 26.0. Limiting F115W to brighter than 23.5 AB reduces the excess to 8.0 ± 4.2. At 915 (+60/−91) kpc the 30″ radius is 133 (+9/−13) pc. The result is consistent with central concentration, without establishing individual membership or completeness.

Finite SCI coverage is above 99.99% in both radial zones. In F115W, short-separation pixel differences imply a noise proxy of 0.098 versus 0.084 MJy/sr. This includes source structure and correlated resampling. It cannot replace artificial-star recovery. Some stripes remain in the display. The astrometric test against compact bright catalog entries gives median offsets of 0.054″ and 0.051″ on the 0.12″ display grid.

[Range fetches](strips25.py) · [Stellar counts](peg25.py) · SQLite `peg_matches25`, `peg_counts25`

## Skyfire

![NIRSpec line centroids and predicted wavelengths](figures/lines.svg)

[Webb GO 5718](https://www.stsci.edu/jwst-program-info/program/?program=5718) · NIRSpec G395M · [Skyfire paper](https://arxiv.org/abs/2609.00112)

| Source | ICRS degrees | Oxygen redshift | Age in Gyr | Hα test |
| --- | --- | ---: | ---: | --- |
| 12630 | 214.869654, +52.855608 | 5.10202 ± 0.00008 | 1.142 | 4.00582 µm, +6 km/s |
| 19346 | 214.886810, +52.824631 | 6.18813 ± 0.00019 | 0.893 | Beyond coverage |
| 533583 | 214.952228, +52.848185 | 6.72501 ± 0.00011 | 0.802 | 5.07133 µm, +10 km/s |

Positioned windows on the stronger [O III] line predict the weaker line to within 7 km/s in all three cases. The Hβ test for 19346 is weaker, formal S/N 3.6 with a −115 km/s centroid shift. The [O III] flux ratios are 2.77, 2.77 and 2.67. The narrow windows can lose wings and the error model omits wavelength systematics. The published redshift 5.103 for 12630 differs from the oxygen estimate by about 48 km/s, larger than the formal centroid error alone. A common redshift is well supported at ordinary resolution. No new classification is assigned.

Planck18 gives proper scales of 6.36, 5.74 and 5.47 kpc per arcsecond. A flat H₀ = 70, Ωₘ = 0.30 comparison changes the corresponding ages by about 16, 12 and 10 Myr. The atlas uses comoving distance and model lookback time separately.

[Calibrated spectrum for 533583](https://mast.stsci.edu/search/jwst/api/v0.1/retrieve_product?product_name=jw05718-o101_s000533583_nirspec_f290lp-g395m_x1d.fits) · [Numerical spectra](spectra.npz) · [Line measurements](sky25.py) · SQLite `spectrum25`

All derived plots and reductions are part of Parallax by Aaron South. Roman WFI credit NASA, STScI and Caltech/IPAC. Webb credit NASA, ESA, CSA, STScI and the observing teams. [Source terms](../SOURCES.md).
