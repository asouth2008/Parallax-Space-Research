# Parallax v28 · From pixels to predictions

**Aaron South** · 19 December 2026 · [Research ledger](README.md) · [Products, URLs, request parameters and SHA-256](products.csv) · [MAST times and access](visits.csv)

## Orion

![Webb Orion fingers](figures/finger.jpg)

A 68.04″ field centered on ICRS 83.80565°, −5.34855°. North is up, east left. R/G/B are F470N, F212N and F162M. Several narrow filaments diverge near a bright star. The different filters emphasize different parts of a bow. The F162M rim and the apparently longer F182M feature are plausible pattern tracers. Neither identifies a persistent parcel of gas. No continuum subtraction or unambiguous chemical identification is implied by color.

| Webb F162M | Roman F158 |
|---|---|
| ![Webb 2022](figures/oj162.jpg) | ![Roman 2026](figures/o1581.jpg) |
| [F182M](figures/oj182.jpg) · [F212N](figures/oj212.jpg) | [F213](figures/o2130.jpg) |

The close field is 16.04″ across. The atlas draws rings on the **predicted** positions of knots 10–12. Cyan is 11 and pink is 12. White circles compare a common velocity with the individual vectors. At a chosen year the markers can fall on empty sky. Compare fixes the Webb and Roman halves to their original WCS, retaining their residual shifts. The Gemini position epoch is a switchable assumption. The in-plane separation is computed from the vector difference. The 3D view adds the trial offset in quadrature, keeping the image unchanged. The radial model uses the Gomez et al. ejection position cited by Bally and a 1,200 yr timescale chosen to approximate the present flow speed.

GO 1256 NIRCam acquired 27 September–2 October 2022, public metadata date 2 October 2023. The products were made 25 September 2026. Roman 1083 WFI16 and WFI18 acquired 8 October 2026, calibrated files created 4–5 December. The public CAL bytes were accessible on 19 December. Roman filedate does not establish first release. No change in archive metadata creates a new epoch.

[Detector processing](roman28.py) applies the photometric conversion to MJy/sr, evaluates the local inverse GWCS on a 31 × 31 grid and interpolates onto a 0.08″ grid. Invalid, saturated and nonfinite interpolation samples are excluded. The comparison additionally requires nearest DQ zero. [Webb downloads](webb28.py) use a 57,600-byte header and a half-open SCI byte range, both hashed separately. The mosaics use finite SCI pixels in MJy/sr without a separate weight cut. [Common planes](planes28.py) are bilinear 0.04″ grids. [Numeric cutouts](knots.npz) preserve eight central 101² samples at 0.08″, center index 50, increasing rows south and columns west. NaNs denote unavailable samples. Display uses separate percentile/asinh stretches and JPEG compression.

[Registration](knots28.py) subtracts a 0.56″ Gaussian background after approximate smoothing (0.106″ Webb, 0.036″ Roman sigma). This is a morphology check with residual PSF mismatch. Compact controls have strong local maxima in both short Webb bands, clean Roman cores, peak correlation ≥0.68 and interior maxima. They may include knots and moving stars. The 0.08″ shift grid extends ±0.48″ per axis. Knot fits require ≥32 samples valid for every shift, with radii 0.65, 1.15 and 1.6″. Null scores in [registration.csv](registration.csv) mean insufficient common support. Correlation heights are not probabilities. The later F158 exposure appears in the viewer because of its higher local coverage. [Predictions](epochs.csv) use the midpoint of each mosaic's acquisition window. The contact trial uses a fixed depth and zero relative radial velocity.

## A foreground test

| Legacy Surveys DR10 grz | Pan-STARRS1 gri |
|---|---|
| ![Legacy](figures/LS.jpg) | ![PS1](figures/PS.jpg) |

The quasar at center and the bright reference star above it recur in both surveys. Two extended red structures west of the quasar also appear in both. Their projected proximity provides no evidence of a lens or shared distance. The 361² common grid is 0.23″ per pixel. Stack header MJD values in [optical.csv](optical.csv) cannot give unique exposure times. Original-grid positive, sky-subtracted centroid apertures use 1.5″ and 2.3″, sky 4–6″. Native counts are incomparable across stacks. The star is a positional check only. The synthetic planet shading encodes no weather data.

[limb28.py](limb28.py) rotates the tangent-plane offsets to the projected pole and equator. The pole approximation is 268.056595°, +64.495303° with median offset 0.011° from Horizons NP.ang. The semiminor axis is a√(sin²B + (66854/71492)² cos²B), B the subobserver latitude. Cubic interpolation and bracketed roots give [contact times](contacts.csv) in minutes from 04:00 UTC. The 724 minute samples reproduce the previous directions within 0.00005″ after applying the aim shift. This tests consistency with the old track. Both use Horizons. La Palma, Greenwich and Denver use geodetic east longitude, latitude and height in km recorded in the URLs.

The [spectral comparison](lines.csv) uses windows within 2,500 km/s of each trial line and local median wings 5,500–9,500 km/s away. Flux density units are 10⁻¹⁷ erg s⁻¹ cm⁻² Å⁻¹. Formal errors cover the line-window mean only. Each edge contrast uses seven medians over 3 nm blocks per side, 5,000 independent block resamples. The viewer bins the spectrum into 2 nm inverse-variance means for display. Relative depth comes from Planck18. The green line is the spectrum and amber ticks are redshift predictions.

## A wider visual search

| Carina NIRCam | Carina WFI |
|---|---|
| ![Webb](figures/pillar.jpg) | ![Roman](figures/pillarIR.jpg) |

ICRS 159.213°, −58.624°, 68.04″ field. Webb GO 2731 F470N/F187N, 3 June 2022, released 13 July 2022, reprocessed 12 October 2026. Roman 1059 WFI05 F213/F158, 23 October 2026, files made 4 December. The scalloped western rim is conspicuous in the Webb bands. The streaks around the bright southern star and the holes in Roman make a motion interpretation unreliable. This was a morphology screen. The near-IR bands respond to different radiation, so a weak broad-band rim is not evidence of fading.

[Legacy DR10 near Abell 3128](figures/abell.jpg) · [PS1 y in Orion](figures/opt.jpg). The first is an exploratory 216″ field at 51.9°, −52.55° with several elongated systems. No image counterpair or lens model was established and this field does not retest the earlier specific candidate. The second has conspicuous streaks and discontinuous backgrounds. It was rejected as a motion reference.

## Other scales and credits

[Gravity code](gravity28.py) · [Encounters](gravity.csv) · [Draw summaries](sensitivity.csv). Model time in Gyr, radii in kpc, mass in 10¹² solar masses and speeds in km/s. Gold marks 300 kpc. The orbital plane can be rotated. The viewer interpolates 101 samples up to each first minimum and stops each track there. The exact times are solved in the integrator. The shared star view uses the two existing GO 9294 records and the v27 matched 9.68″ MIRI crops.

Parallax code and derived presentations by Aaron South under the project license. [Source policy](../SOURCES.md). Original observations retain their own terms. These are derived comparison cutouts, not releases of third-party originals. Credit NASA, ESA, CSA, STScI and the JWST 1256, 2731 and 9294 observing teams, NASA Roman, STScI, Caltech/IPAC and the 1059 and 1083 teams. [MAST acknowledgments](https://archive.stsci.edu/publishing/mission-acknowledgements) · [MAST attribution](https://archive.stsci.edu/publishing/data-attributions) · [Gemini and Bally et al.](https://arxiv.org/abs/1502.04711) · [Gaia/DPAC](https://www.cosmos.esa.int/web/gaia-users/credits) · [Bailer-Jones et al. via GAVO](https://dc.zah.uni-heidelberg.de/tableinfo/gedr3dist.main) · [SDSS-IV](https://www.sdss4.org/collaboration/credits/) · [Pan-STARRS1 Science Consortium and STScI](https://outerspace.stsci.edu/display/PANSTARRS) · [DESI Legacy Imaging Surveys, DECaLS and DES](https://www.legacysurvey.org/acknowledgment/) · [NASA/JPL Horizons](https://ssd.jpl.nasa.gov/horizons/). Use each facility's full acknowledgments and applicable data citations for publication.
