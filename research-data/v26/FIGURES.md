# Parallax v26 · Four fields, six studies

Aaron South · 19 December 2026 · [Offline viewer](../../parallax/Parallax-v26.html) · [Products, UTC times and SHA-256](products.csv) · [Methods](README.md) · [Rebuild](REBUILD.md)

Choose **Field research**. The six studies start at **Cygnus colors**. Use **Trace the evidence** for the source records. Images face north with east to the left. All positions are ICRS in degrees. Color images use independent display stretches.

## Cygnus

| Eastern field · 314.550000°, +43.790000° | Western field · 312.830000°, +44.266000° |
| --- | --- |
| ![Roman F184 and F213 in eastern Cygnus](figures/gulfcolor.jpg) | ![Western comparison](figures/westcolor.jpg) |

Each image covers 176.11″. Roman F184 contributes blue and F213 amber. The viewer aligns both filters, marks the center, and lets you select the nearest star with two measurements. Dark cores often indicate masked pixels.

**A reproducible check at 314.550141°, +43.789282°.** The eastern F213 label 1729 has F184 − F213 of 0.026 and 0.034 AB mag in two placements. The first PSF measurements give approximately 55,848 and 57,177 nJy. Among 653 eastern repeats the median displacement is 0.014″ and median color shift +0.005 mag with 0.025 mag robust scatter. Between western WFI12 and WFI03, 731 repeats have median displacement 0.016″ and shift −0.024 mag with scatter 0.028 mag. Do not read changes of a few hundredths as secure variability.

![Roman counts, colors and independent dust comparison](figures/dust.svg)

**Redder fields have fewer bright sources.** Across 17 matched placements, 34,137 of 34,627 selected F213 measurements have a usable F184 counterpart. These are repeated measurements, including overlapping regions. A 2″ shift leaves 84 positional coincidences under the standard selection before the F184 S/N cut. Field median color and selected source density have Spearman ρ = −0.863. Leaving out one placement gives −0.909 to −0.835. The brighter, more isolated and zero-flag tests give −0.902, −0.951 and −0.865.

An independent [IRSA dust map](https://irsa.ipac.caltech.edu/applications/DUST/) gives ρ = +0.657 between full-column SFD E(B−V) and median color. Restricting the comparison to the 14 eastern placements gives +0.886. The western lines of sight weaken the agreement. Foreground stars, grain temperature, unresolved dust, crowding and source selection can all change the relation. These ranks do not identify a cloud distance or individual stellar reddening.

[17 pairs and five selections](placements.csv) · [1,384 interactive matches](matches.csv) · [Detector projections](cyg26.py) · [Matches](dust26.py) · [Dust extraction](map26.py) · [First eastern exposure](https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/r0108909002001003019_0001_wfi01_f184_cal.asdf) · SQLite `fields26`, `cyg_pairs26`, `cyg_checks26`

## Pegasus W

**358.312428°, +22.102411°** · 120″ field · [HST 16916 DOI](https://doi.org/10.17909/qfev-qm94) · [Webb 7119](https://www.stsci.edu/jwst/phase2-public/7119.pdf) · [Webb 7196](https://www.stsci.edu/jwst-program-info/program/?program=7196)

| ACS F606W / F814W · June 2022 | NIRCam F090W / F150W · November 2025 |
| --- | --- |
| ![Hubble](figures/hst.jpg) | ![Webb](figures/short.jpg) |
| GO 7196 F277W | GO 7119 F277W |
| ![Earlier Parallax control](figures/oldL.jpg) | ![Independent program](figures/newL.jpg) |

The black gaps are important. GO 7119 covers 2,722.19 arcsec² inside 30″ and 4,554.28 arcsec² between 30″ and 60″ in both short bands under the stated mask. Multiplying the outer count by 0.5977 accounts for the smaller usable control area. Assuming one third would overstate the central excess.

![Matched compact catalog colors at the center and in the annulus](figures/diagram.svg)

| Selection | Center | Annulus | Area-corrected excess |
| --- | ---: | ---: | ---: |
| F090W compact, 0.09″ match | 265 | 81 | 216.6 ± 17.1 |
| Compact in both bands | 255 | 72 | 212.0 ± 16.8 |
| All finite-color pairs | 388 | 260 | 232.6 ± 21.9 |
| Compact and F090W brighter than 24.5 AB | 51 | 15 | 42.0 ± 7.5 |
| v25 F115W compact control, GO 7196 | 28 | 21 | 21.0 ± 5.5 |
| Same control brighter than 23.5 AB | 14 | 18 | 8.0 ± 4.0 |

The two v25 controls use their original near-complete coverage. Differences between programs also reflect their filters, exposures, detection pipelines and sky coverage. The 7119 compact excess ranges from 212.8 to 218.0 under 0.05″–0.15″ matching. Opposite 2″ shifts give zero and two finite pairs. At the [published 915 kpc distance](https://arxiv.org/abs/2301.04157), 30″ projects to about 133 pc. The annulus could contain members. Star formation history and membership require further evidence.

**Independent checks.** Hubble F814W has 75 nearby peaks in 77 usable bright-star searches, against one in each shifted set. Of 43 covered compact v25 positions, 37 match GO 7119 F277W within 0.12″, against zero in both shifted controls. Median GO 7119 minus 7196 F277W magnitude is +0.018 with 0.085 mag scatter. The central F090W and F150W blank-aperture scatters are 1.99 and 1.69 nJy, rising above their outer values of 1.81 and 1.43. These are empirical noise proxies. The proposal’s planned S/N and completeness require separate recovery tests.

[Individual matched colors](cmd.csv) · [Noise estimates](depth.csv) · [FITS range extraction](get26.py) · [Area and controls](peg26.py) · [F090W catalog](https://mast.stsci.edu/search/jwst/api/v0.1/retrieve_product?product_name=jw07119-o001_t001_nircam_clear-f090w_cat.ecsv) · SQLite `colors26`, `peg_reg26`, `peg_rows26`, `peg_cross26`

## Spectral tests

![On-source and background spectra for the two IFU studies](figures/spectra.svg)

Flux integrals below are in 10⁻¹⁷ erg s⁻¹ cm⁻². The displayed controls overlap. Their scatter estimates describe residual structure and are not independent Gaussian error bars.

### 3I/ATLAS

**Webb moving-target reference 106.728608°, +19.272982°** · [DD 13145, PI Martin Cordiner](https://www.stsci.edu/jwst/phase2-public/13145.pdf)

The [science cube](https://mast.stsci.edu/search/jwst/api/v0.1/retrieve_product?product_name=jw13145-o001_t001_nirspec_prism-clear_s3d.fits) spans November 5, 2026, 16:24:45.589–20:08:56.601 UTC. The [separate background](https://mast.stsci.edu/search/jwst/api/v0.1/retrieve_product?product_name=jw13145-o002_t002_nirspec_prism-clear_s3d.fits) spans 20:41:38.886–00:25:49.898, ending November 6. These are FITS science intervals within the longer visits. The science cube has S_BKDSUB COMPLETE. The combined and observation-001 masked science arrays match exactly.

| 0.30″ radius | Integral | Spatial scatter | Spectral scatter | Nod integral |
| --- | ---: | ---: | ---: | ---: |
| CO₂ window, 4.265 µm | +0.037 | 0.027 | 0.043 | −0.061 |
| CO window, 4.675 µm | +0.053 | 0.080 | 0.063 | +0.132 |

The sky residuals compete with both integrals. Three times the larger empirical science scatter gives sensitivity scales of about 1.28 × 10⁻¹⁸ and 2.39 × 10⁻¹⁸ erg s⁻¹ cm⁻² respectively. These are descriptive scales for these apertures and windows. Diffuse emission could be removed by the local background. Neither a secure gas detection nor a production rate follows.

**Geometry check.** At November 5 18:16:51 UTC, [JPL Horizons](https://ssd.jpl.nasa.gov/horizons/) gives 12.546823 AU from Webb, 13.038285 AU from the Sun and a 100.864″ separation between the geocentric and Webb directions. The Webb direction is 0.013″ from the cube reference. A 0.30″ radius projects to 2,730 km. The archived two-day track gives 13.040742 AU at reception and 13.038284 AU after allowing 6,260.9 seconds of light travel. Both use Horizons. This checks timing and interpolation within a shared orbit solution. Select **Open track at emission** to inspect the earlier 3D trajectory.

[Observer request](orbit26.py) · [Apertures](apertures.csv) · [Extraction](ifu26.py) · SQLite `predictions26`, `geometry26`

### Pablo’s Galaxy

**53.165310°, −27.814139°** · [GO 8213, PI Jan Scholtz](https://www.stsci.edu/jwst/phase2-public/8213.pdf) · [MIRI CH2-SHORT](https://mast.stsci.edu/search/jwst/api/v0.1/retrieve_product?product_name=jw08213-c1001_t001_miri_ch2-short_s3d.fits)

The archive target is Pablo_galaxy. The proposal abstract spells the number GS-15078. [D’Eugenio et al.](https://www.nature.com/articles/s41550-024-02345-1) use GS-10578 and z = 3.064 ± 0.002. We keep the proposal position and test the paper’s redshift as an explicit hypothesis. For H₂ 1–0 S(1) at 2.121833 µm this predicts 8.62313 ± 0.00424 µm. The proposal requests sensitivity near 8.586 µm.

At 0.34″ radius and 0.0078 µm half-width, the combined product gives +3.27 in the proposal window and +0.93 at the stellar prediction. The latter has spatial and spectral scatters of 0.57 and 0.70. Six of 16 offsets and six of 22 nearby windows are at least as extreme there. The science-only reduction gives +3.29 and +0.90 using the same target exposures.

**The larger signal fails a width check.** Halving the proposal window gives −1.05. The broad interval includes two peaks, and both background patches also show structure near 8.59 µm. These results leave the molecular identification unresolved. The next useful check is a split by detector dither with an independent fringe treatment. Planck18 gives an age of 2.094 Gyr and a comoving distance of 6.566 Gpc conditional on the paper’s redshift.

[Extraction code](ifu26.py) · [All 36 measurements](apertures.csv) · [Spectra](extractions.npz) · SQLite `samples26`, `apertures26`, `trials26`

See [source terms](../SOURCES.md). Roman WFI credit NASA, STScI and Caltech/IPAC. Hubble credit NASA, ESA, STScI and the observing teams. Webb credit NASA, ESA, CSA, STScI and the observing teams. Additional data from NASA/IPAC IRSA and NASA/JPL Horizons.
