# Parallax v32 · Where the light went

Aaron South · 30 December 2026 UTC · [Illustrated route](FIGURES.md) · [Methods for rebuilding](REBUILD.md) · [Data terms](../SOURCES.md)

**Start in Waves.** Compare the filaments at two dates, blink the inner field and select Vectors. The fronts light up well to one side of the radial prediction. Select Sheet and change the direct arrival year or source distance. The path length, dust position, surface angle and the prediction for a flat sheet change. The observed vector stays fixed. Try Luna as a counterexample. On a phone, tap Model.

**Follow the same sky in Layers.** Change the selected Roman knot, move between telescopes, then choose Depth or Ring. The light limit in the 3D map now follows the selected redshift and cosmology. The plot uses comoving radius and a separate lookback clock. **Spin CO** carries the lane measured in v31 into a velocity field. **Fields** follows a curved rim in M33 and includes a separate Roman false alarm. Choose v31 to return to earlier work or navigate from the 3D map.

## What changed in the archive

[Products and credits by ID](products.csv) · [Webb sweep](sweep.csv) · [Cas A release check](status.csv) · [Query receipts](inventory32)

MAST checked 2026-12-30 UTC, around 01:27–01:46. The 162 Webb CAOM level 3 image rows in MJD 61386–61405 include 158 PUBLIC and four future Abell 370 records with exclusive access. 54 rows start on or after December 12. There are 121 rows in v31’s narrower release window. The Roman WFI09 sample contains 3,620 WFI_IMAGE records for Dec 12–30 across 11 programs including 2,026 from Dec 19 onward. The same counts in the overlapping windows give no evidence of a surge since v31. Counts alone do not establish identical inventories. This is a detector sample and an image-release search, incomplete for parallel fields, spectra and newly processed files. The round advances by opening unused observations. No additional post-v31 epoch is claimed.

I inspected north-up image grids for Cas A, UDS, M33, the Dec 29 Roman parallel, a Dec 29 HLWAS F158 field and additional Webb targets. IC 3459 shows an elongated stellar concentration. The central SUSPENSE strip is mostly a gap. The UM461 detector-centered cut is striped, and the Phantom rim cut has bright filaments and an edge. Those exploratory frames support no velocity or variability claim. Some nominal centers missed the array, including the co-scheduled NIRCam pointing near the M33 rim. No photometry from an empty center. JWST 12581 was attempted but lacked a verified central cut in this run.

For Webb, start/end come from DATE-BEG/DATE-END, created from DATE and release from CAOM t_obs_release. These can span many contributing exposures. SCI and WHT byte ranges have exclusive upper endpoints and their own hashes. Four visual-only exploratory SCI cutouts lack WHT. Reprocessing with jwst_1584.pmap does not create another visit. For Roman use exposure start and end, ASDF creation and filedate separately. The exact-ID Roman CAOM request returned zero rows. Public products could be downloaded by the check date. First-publication dates are unverified. For Hubble, the times come from the HLSP headers. Dates absent from source metadata stay blank. UDS grism fits and PAWS velocities are archival reanalysis.

## Cas A · an off-axis prediction

[GO 8527, Peek and team](https://www.stsci.edu/jwst-program-info/program/?program=8527) · [Visit status](https://www.stsci.edu/jwst-program-info/visits/?program=8527) · [Score ledger](rays.json) · [Tiles](tiles32.csv) · [Plate fits](plates.json) · [Measurement](rays32.py) · [Surface calculation](angles32.py)

The 52 listed visits were marked Archived in the visit table. This status alone cannot certify complete coverage, a failure reason or public access. Verify the actual F444W and matching short-band weights. Greebo 052 falls between 022 and 023. It is an October observation, despite its high number. F444W 051 spans **2026-01-13 09:27:45.947–09:59:58.600** and CAOM shows EXCLUSIVE_ACCESS until the listed 2027-01-13 15:07:31.999 UTC. Maki 039 and Luna 045 are similarly restricted. Do not count these as validations. October supplies additional earlier photons. December Greebo is a new analysis of the v31 pair. Maki and Luna are separate directions, with the second visit released Dec 29, 2026.

| F444W · acquisition in 2025 | Out / across ″ | Static | 17.9 mas/d | Reverse | Flat | Free 2D | Outward beats fixed |
|---|---:|---:|---:|---:|---:|---:|---:|
| Greebo Oct 7–21 | +.246 / +.198 | .643 | .790 | .310 | .025 | .891 | 14/16 |
| Greebo Dec 15–28 | +.213 / +.193 | .686 | .824 | .356 | .058 | .907 | 15/16 |
| Maki Dec 15–28 | +.259 / −.294 | .333 | .442 | .173 | .280 | .463 | 9/16 |
| Luna Dec 15–28 | +.037 / −.096 | .761 | .683 | .591 | .289 | .797 | 1/16 |

ICRS reference 350.86570833°, +58.81372222° near the [expansion center](https://arxiv.org/abs/astro-ph/0104188). For position angle a from the field toward the remnant, use axes (cos a, sin a) and (sin a, −cos a) in (south, west). 0.08″ pixels, positive WHT. Mask bright F200W peaks (F070W at Luna), dilate 9 pixels, subtract Gaussian scales 1.3 and 13 pixels, clip at five robust sigmas. Search ±16 pixels in both axes with overlap-normalized correlation, refine quadratically, subtract median short-band star displacement. Scores use a common interior mask. Free 2D maximizes the fit, so the score advantage alone is optimistic. The local 155-pixel boxes overlap in shifted support and are descriptive checks. The short-band fit uses 312 October matches, with 0.015″ median affine residual and maximum corner distortion 0.0016″ after translation. [Affine check](orient32.py). The October interquartile ranges of local fits are about .19–.26″ outward and .16–.26″ across. More masking and a seven-pixel high-pass scale give .219″ and .208″. Bright star wings, changing illumination and multiple sheets may bias any translation.

The Oct 7–12 and 12–21 radial increments are .076″ and .160″. Combined they come within .010″ of the direct radial fit and share those dates. Scaling the Oct 7–21 sky vector to Dec 15–28 gives .2807″ south and .0565″ east versus .2779″ and .0726″ measured. **The vector misses by .0163″** in a retrospective transfer. The next check freezes .3246″ south, .0654″ east from the October endpoints for the 15.53343 d between 050 and 051 starts. Compare against zero, the v31 radial .2780″ and a sky-parallel dust surface. Use the same stars, masks, filters and spatial boxes and report the full error vector, even if the pattern changes.

Use [3.4 kpc with ±0.3 kpc sensitivity](https://ui.adsabs.harvard.edu/abs/1995ApJ...440..706R/abstract) and direct arrival 1680 as assumptions. For elapsed light distance q and separation θ, observer-to-dust distance d = q(2D+q)/[2(q+D(1−cos θ))]. The depth toward us z = D−d cos θ and transverse radius r = d sin θ. Greebo lies about 44.7 pc behind and 41.6 pc across under this prescription. On a local plane z = z₀ + gΔr + fΔy, assume the minimum angular velocity normal to contours of total path. Equate its two components to the fit. This gives **46.8°** inclination in October, **47.2°** in December. The October distance scenarios span 44.2–49.7°, and direct arrival 1660 or 1700 gives 46.6–47.0°. These are conditional scenarios. The scalar radial-slice angle stored in geom[1] ignores transverse motion. Neither angle fixes the grain velocity. Luna and Maki have poor evidence for a common plane.

## UDS · separate a curved chain along the line of sight

[Positions and joint fits](counterparts.csv) · [Fluxes](colors32.csv) · [Crossmatch](depth32.py) · [3D-HST v4.1.5](https://archive.stsci.edu/missions/hlsp/3d-hst/RELEASE_V4.1.5/UDS/) · [Momcheva et al.](https://doi.org/10.3847/0067-0049/225/2/27) · [VizieR](https://vizier.cds.unistra.fr/viz-bin/VizieR?-source=J/ApJS/225/27)

The v31 knots match 3D-HST UDS-06 and UDS-17 near ICRS 34.3997°, −5.195°. Hubble GO 12328 observed F140W and G141 on 2011 Aug 27 and Dec 21. Compare Roman F146 with Webb 1837 in 2023 and the previously unused 7814 medium bands from 2025 Jul 25 and 2026 Jan 20. A local translation fitted to 16 unrelated F200W peaks outside 1″ of the targets is 0.132″ west, 0.035″ south, median residual .046″. Corrected matches within .18″ give 4/4 versus zero for all four 2″ translations. A small matching radius and a sparse catalog cannot rule out blends. The nearest entry in the [DJA public v4.4 extraction list](https://s3.amazonaws.com/msaexp-nirspec/extractions/nirspec_public_v4.4.html) is over 71″ away. This excludes no unlisted spectrum.

| Knot · ID | Offset ″ | Joint z (95% interval) | Emission lookback | Contamination |
|---|---:|---:|---:|---:|
| A · 24236 | .081 | 1.675 (1.434–2.015) | 9.66 Gyr | .41 |
| B · 24707 | .039 | .633 (.563–.653) | 5.91 Gyr | .17 |
| C · 24486 | .016 | 1.442 (1.355–1.470) | 9.12 Gyr | .32 |
| D · 24588 | .144 | .640 (.597–.653) | 5.95 Gyr | .38 |

These are joint photometry and grism estimates, z_best_s=2 and no reference z_spec. No covered Hα estimate reaches 3σ. A has max_contam 2.46. The four ranges cannot describe one redshift simultaneously. A/C and B/D each overlap, so even the number of distinct systems remains uncertain. Compare fixed 0.30″ apertures after median sky subtraction on the valid placement footprint, with approximate Gaussian FWHM .28″ and .40″, ±.08″ shifts and nearby sky scatter. The short-wave PSF floor is .08″. There is no total-flux correction. In the .28″ calculation F360M/F140M ≈ 6.73, 1.63, 2.35, .95 from A to D. Dust, lensing of different source regions and contamination are live alternatives.

For H₀=70 km/s/Mpc and Ωm=.30 in a flat universe compare with 67.4 and .315. Use comoving distance D for the map, proper transverse distance D/(1+z) for physical scales and the lookback integral for the clock. The trial critical radius is 4π(σ/c)²(1−Dforeground/Dbackground). For B to place A and C on critical circles individually requires 321 and 386 km/s, while D would require 539 and 428. These are scale checks, without a fitted mass distribution. Multiple images need not sit on the critical curve. Resolve emission lines for A/C and measure a foreground dispersion before testing a mass model. Compare with the actual J1331 control in the atlas.

## M51 · put the cold gas in motion

[IRAM PAWS](https://www.iram.fr/ILPA/LP003/readme.txt) · [Cube extraction](velocity32.py) · [Fits](flow32.py) · [Every position](gas32.csv) · [Spectra](co32.npz) · [Fold results](flow.json) · [Geometry and prior kinematics](https://arxiv.org/abs/1401.3759)

PAWS, Schinnerer, Pety and collaborators, PdBI plus IRAM 30 m, 2009–10 campaign. FITS DATE 2011-07-19, first public data release 2013-04-08. The cube header gives 1.16″ × .97″ at 73° despite the readme's nominal 1.11″ major axis. Use its WCS, 5 km/s channel spacing and relative zero. Convolve to 1.5″ and sample the v31 central and northern sightlines, plus 202.467038°, +47.201333° near (−4.8,+22.8)″ from 202.469°, +47.195°. Store quantized spectra in hundredths K in gas32 row order. Remove the median beyond |195| km/s, locate a smoothed peak within ±170 and integrate ±30 km/s. The lane gives 108.43 K km/s versus 108.73 from the dilated-mask map. The selected central median integrated-intensity ratio is 1.004. The centroid −80.84 km/s has conditional 16–84% spread −81.81 to −79.87 from 2,000 independent noise trials. This understates correlated-channel and line-selection uncertainty.

Fit c + A cos φ with a robust soft-L1 loss in the deprojected 8–24″ ring, using PA 173° east of north, inclination 22°, trial center 1.409″ east and .929″ north, and smoothed peak / raw robust noise ≥6. The 461 v31 positions are CO-selected and beams are correlated. Fit eight times excluding a 45° sector and a 3″ buffer. Median absolute errors in km/s are 14.52 for the disk, 56.99 for the training median, 92.78 reversed and 56.77 rotated. Sector 2 favors the constant, 11.9 versus 20.4. The 266 northern placements at 30.1–82.5″ give 6.13 km/s with the frozen disk. This extrapolation samples primarily one side.

Projected amplitude 62.14 km/s, 59.17–66.33 omitting sectors, 62.13–62.15 under 20/45 km/s windows, 66.79 outside 16″. A constant-amplitude disk predicts −59.95 at the marker. The −20.89 residual alone cannot identify a shock, stream or torque. At 8.4 Mpc, 20″ spans 814 pc. Holding the projected amplitude fixed, 17°, 22°, 27° inclinations give spherical v²r/G proxies 8.55, 5.21 and 3.55 billion solar masses. A disk and noncircular motion can change that interpretation. No dark fraction follows. Flipping the near side reverses the apparent rotation sense but leaves those proxies unchanged.

## M33 and the Roman false alarm

[Sector measurements](shell.csv) · [Ring method](arc32.py) · [GO 9622](https://www.stsci.edu/jwst-program-info/program/?program=9622) · [Roman apertures](south.csv) · [PSF controls](checksouth.csv) · [Full comparison](checksouth32.py)

The Dec 20–21 MIRI image at 23.53193495°, +30.77457208° has a point near a faint 9″ rim. Released Dec 22 at 06:40:20.993 UTC. Use .95″ approximate common Gaussian resolution. For 12 sectors compare 7.5–10.5″ with 3–6″ and 12–15″. The rim exceeds the **mean** of its neighbors in 9, 7 and 8 sectors at 7.7, 10 and 21 µm. It exceeds **both** in 7, 5 and 0. F770W median rise is .052 MJy/sr, changing to .014 or .063 at radii 8 or 10″. One of 40 displaced centers equals or exceeds its value. The centers overlap, the rim was selected visually and F2100W shows a strong background discontinuity. A shell is unconfirmed. If in M33 at the v29 trial 809 kpc, 9″ is 35.3 pc. A constant 10 km/s would imply 3.45 Myr. A velocity ellipse through the center would distinguish expansion from projected arcs. The NIRCam parallel misses this position.

Dec 29 Roman 1098 WFI09 F129, 08:54:58–18:09:32 UTC by starts. Four calibrated frames and 13 catalog samples from one placement. In the 84.0710885°, −33.5995718° field the largest early-minus-late change of 86 small-aperture comparisons is −.686 at 84.06711888°, −33.59464041°. The same object's median-normalized PSF change is −.020 after common-mode correction among 17 clean matches in all catalogs (sample robust scatter .064). The PSF change fails to reproduce the large swing. Pixel masks, low signal, changing aperture losses and background residuals matter. This does not prove constancy.

The older clock at 136.35380362°, −70.06509319° has the same 254 F129 IDs as sequence31 through Dec 20 10:46:42.292 UTC. No new detector test. The position search returned no later WFI_IMAGE start than Dec 22 for AT 2026aobq, Dec 15 for AT 2026anyj or Oct 20 for the Brick and B 452. These are index limits. Original reports remain their teams' work.

## Credits and reuse

Parallax by Aaron South. The repository code license and [source-specific requirements](../SOURCES.md) remain distinct. Observations from NASA Roman, NASA/ESA/CSA Webb and NASA/ESA Hubble were obtained through STScI MAST. Credit the program teams, STScI, Caltech/IPAC for Roman, the PRIMER and 3D-HST collaborations, Momcheva et al. and Skelton et al., CDS VizieR, DJA and IRAM PAWS. Only derived visualizations and measurements are added, with source links in the product ledger. No restricted observations, paper figures or full upstream catalogs are redistributed.
