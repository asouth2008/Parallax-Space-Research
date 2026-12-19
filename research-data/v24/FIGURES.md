# Parallax v24 · Inspect the evidence

Aaron South · 19 December 2026 · [Methods and rebuild](README.md) · [Exact product links, times and checksums](products.csv) · [Measurements](evidence24) · [Machine-readable release manifest](RELEASE.json)

Open Field research in the [offline viewer](../../parallax/Parallax-v24.html). Each control below has a corresponding panel. The links here refer to the repository. In the downloaded research ZIP, figures are in `cosmos/figures24`, measurements in `cosmos/assets/evidence24`, scripts in `v24` and the database at the root.

## One dip, three detector frames

![41 relative F129 measurements and selected frames](figures/Pulse.svg)

**A Roman dip** · ICRS 136.35380362°, −70.06509319° · first label 957 · program 1098 · WFI01 F129 · December 18, 2026

The earlier and later high points are separated by a shallow trough. The orange window covers exposures 51–56 from 14:31:15.916 to 15:01:05.075 UTC. Its median is 2.074% below the rest of the series in PSF flux. Apertures 02 and 04 give 2.575% and 1.859%. The choice of estimator affects whether it passes a 2% threshold. A 3.6″ Gaia DR3 query returned no row. The Gaia result cannot establish novelty.

![Three 35-pixel detector stamps with warm pixels marked](figures/Warm.png)

**Can a warm pixel explain the trough?** The catalog flags all 41 epochs with bit 4096 and adds bit 4 in 13. Orange marks warm pixels in three selected native detector stamps, 0041, 0054 and 0064 from left to right. The closest is 3.09 pixels away. With warm pixels excluded, a four-pixel radius gives 18,294, 17,676 and 18,325 nJy. The middle point is 3.461% below the flanking mean. With all nonzero DQ removed it is 3.443% lower. At radii two and six with the basic mask the contrast is 3.461% and 3.441%. The catalog PSF contrast is 3.204%, against −0.194% median and 0.751% robust scatter for the 30 nearest comparison objects with S/N above 100.

This weakens a direct warm-pixel explanation. The 3.46% comparison deliberately picks bright flanks after seeing the light curve. The 2.07% comparison uses the full rest of the series. Neither is an independent repeat or a formal detection probability. The series stays on nearly the same pixels. Flat-field errors, a blend, PSF changes or stellar variability could mimic a dip. Test a new F129 sequence with a detector offset, a comparable cadence and uninterrupted coverage through both sides of a trough. No period or transit is assigned.

[Catalog analysis](series24.py) · [Relative curves](curves.csv.gz) · [Detector photometry](warm24.py) · [First catalog](https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/r0109801024001001001_0001_wfi01_f129_cat.parquet) · [Middle detector image](https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/r0109801024001001001_0054_wfi01_f129_cal.asdf) · SQLite `curve24`, `warm24`, `bins24`

## Opposite sides of NGC 5195

| F062 | F158 | F146, separate program |
| --- | --- | --- |
| ![Blue optical](figures/BridgeF062.jpg) | ![Near infrared](figures/BridgeF158.jpg) | ![Wide near infrared](figures/BridgeF146.jpg) |

**East and west** · ICRS 202.498290°, +47.266140° · 144.1″ wide · north up and east left · December 16, 2026

The optical image shows a dark lane east of the bright center. Compare medians in opposite 90° sectors, selecting only their common valid pixels. At 20–40″ the east/west ratios at Gaussian σ 0.6″ are 0.728, 1.051 and 1.069 in F062, F158 and F213. All six matched 15° slices have the same sign in each band. The [separate F146 observation](https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/r0102823031001001001_0001_wfi01_f146_cal.asdf) at 06:10:25.463 UTC gives 1.028, five of six slices above one. It supports a weak infrared asymmetry. Its broad filter is a different measurement.

At σ 1.5″ the four ratios are 0.714, 1.042, 1.058 and 1.018. Removing the tenth percentile outside 54″ as a deliberately aggressive background gives 0.651, 1.062, 1.109 and 1.034 at σ 0.6″. At 10–20″ every ratio drops below one. A galaxy-wide reversal is ruled out by this inner control. Dust or different stellar populations can contribute. The dark central hole in F158 has zero usable area inside 2″. The M51 [Hubble TRGB distance](https://arxiv.org/abs/1606.04120) of 8.58 ± 0.10 Mpc statistical is a system proxy, equivalent to 41.6 pc per arcsecond.

[Program 1089 F062](https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/r0108906044001001001_0001_wfi01_f062_cal.asdf) · [Registration](register24.py) · [Sectors](images24.py) · SQLite `sides24`, `rings24`, `registration24`

## Scale and coverage

| The Antennae, 168.1″ | R136, 121.1″ |
| --- | --- |
| ![Antennae optical and infrared composite](figures/Pair.jpg) | ![R136 with masked stars](figures/Core.jpg) |

**The Antennae** · ICRS 180.470540°, −18.876800° · [WFI03 F158](https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/r0108906043001002001_0002_wfi03_f158_cal.asdf) · December 16

For two 9″ search circles centered at east/north offsets (0, 33.19) and (5.1, −34.3) arcsec, the σ 1″ F158 peaks are (180.470857°, −18.867733°) and (180.472971°, −18.886200°). Separation is 66.87″ or 7.13 ± 0.97 kpc at [22 ± 3 Mpc](https://arxiv.org/abs/0807.3955). The uncertainty shown comes from distance alone. F062, F158 and F184 at σ 0.5, 1 and 2″ span 66.74–68.05″. Local maxima can trace a knot beside a masked center. Their projected spacing cannot identify dynamical centers or their depth.

**R136 core** · ICRS 84.676400°, −69.100800° · [WFI02 F062](https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/r0108906045001001002_0003_wfi02_f062_cal.asdf) · December 16

At the [LMC mean distance](https://doi.org/10.1038/s41586-019-0999-4) of 49.59 kpc, 2″ spans 0.48 pc in radius. The usable fractions within it are 0%, 0.7% and 11.0% in F062, F158 and F213. A central luminosity estimate fails. In the 20–40″ annulus coverage rises above 94% and east/west ratios are 0.178, 0.285 and 0.322. Stars, obscuration, bright gas and a strong sky gradient complicate attribution. The same angular annulus samples 4.81–9.62 pc here and 832–1,664 pc at M51. It cannot stand for equivalent structures.

## Webb and Gaia

| J0146+4914, 22.1″ | M74 parallel, 98.0″ |
| --- | --- |
| ![Candidate magnetic system and eastern neighbor](figures/Polar.jpg) | ![M74 dust filaments and coverage edge](figures/Spiral.jpg) |

**J0146+4914** · 26.64893752°, +49.24523826° · [GO 9294](https://www.stsci.edu/jwst-program-info/download/jwst/pdf/9294/) · [F1800W](https://mast.stsci.edu/search/jwst/api/v0.1/retrieve_product?product_name=jw09294-o002_t001_miri_f1800w_i2d.fits)

A 1.5″ aperture with 3–5″ background gives 78.88, 107.48, 140.37 and 163.80 µJy at F770W, F1280W, F1500W and F1800W. Twelve offset apertures give robust scatters 0.41, 0.74, 1.29 and 2.01 µJy. A nearby eastern glow and a long-wave gradient make background choice relevant. Varying radius from 1 to 2″ and sky annulus to 4–6″ gives F1800W/F770W of 1.94–2.08. A stationary Rayleigh–Jeans spectrum evaluated at the nominal wavelengths gives (7.7/18)² = 0.183. This simple reference fails. A bandpass-integrated, phase-matched model is still needed.

[Gaia DR3](https://gea.esac.esa.int/archive/) 357457350520905216 has parallax 17.6436 ± 0.0822 mas, RUWE 0.954. Inverse parallax gives 56.68 ± 0.26 pc with random error only. The December 12, 2025 sequence from 05:04:36.034 to 06:23:44.240 UTC spans 0.641 of the [reported 2.057-hour cycle](https://doi.org/10.1093/mnras/stac1111). Its colors mix wavelength and time. A particular emission mechanism or companion is unproven. Created October 5, 2026 and released December 12 at 19:20:44.986 UTC.

**M74 offset** · 24.176160°, +15.752930° · [GO 8564](https://www.stsci.edu/jwst-program-info/download/jwst/pdf/8564/) · [F1280W](https://mast.stsci.edu/search/jwst/api/v0.1/retrieve_product?product_name=jw08564-o002_t001_miri_f1280w_i2d.fits)

The target phantom_rim_1A at 24.18542375°, +15.77610278° projects to x = 1181.6–1181.9 on 1032-column images. The adjacent field is useful. F1280W and F1500W have rank correlation 0.934 over 1,084 samples after σ 0.5″ smoothing, falling to 0.323 and 0.280 with opposite 11″ offsets. At σ 1″ it is 0.938. Shared structures and correlated pixels preclude a naive significance test. The 9.84 Mpc [PHANGS distance](https://academic.oup.com/mnras/article/501/3/3621/6006291) supplies the map radius. Acquired December 18, 2025, processed October 25, 2026 and released December 19 at 08:33:35.999 UTC. These products were metadata entries in v23. The measurements here are new.

## Calibration control

**C26202** · 53.1370324°, −27.8634377° · [F213 detector](https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/r0100904051001001001_0001_wfi01_f213_cal.asdf) · [image](figures/Standard.jpg)

Four December 15 F213 PSF fits give 587.75 ± 3.86 µJy (sample standard deviation). The first detector image gives 581.1 µJy inside 1″, with 98.85% grid coverage and 580.7 µJy under the stricter nearest-pixel mask. Roman’s conversion uncertainty is 5.93%. The v23 [Webb SUB640 F210M](https://mast.stsci.edu/search/jwst/api/v0.1/retrieve_product?product_name=jw12537-o018_t029_nircam_clear-f210m-sub640_i2d.fits) control from December 13 gives 627.7 µJy inside 1″. Bandpass and enclosed-energy differences prevent treating this gap as variability.

All figures are derived for Parallax by Aaron South. Roman WFI data from NASA, STScI and Caltech/IPAC via MAST. Webb MIRI data from NASA, ESA, CSA and STScI via MAST. Colors follow increasing wavelength from blue to red with separate stretches. [Credits and reuse](../SOURCES.md).
