# Parallax v26 · Evidence across scales

**Aaron South · 19 December 2026** · [Viewer](../../parallax/Parallax-v26.html) · [Rebuild latest](REBUILD.md) · [Figure guide](FIGURES.md) · [Input ledger](products.csv) · [Checksums](RELEASE.json)

## Research ledger

1. **Cygnus.** Compare registered F184 and F213 frames and select any of 1,384 repeat matches. The color–density trend survives all five cuts. The dust map agreement varies by region. A distance-resolved extinction sample would help separate populations.
2. **Pegasus W.** Compare the two sharpness-matched display pairs and change the color–magnitude selection. The deeper program has incomplete coverage of the annulus. A central concentration survives the measured area correction. Inject and recover stars across both bands before drawing population conclusions.
3. **3I/ATLAS.** Change apertures and compare the off-target observation. Both windows remain vulnerable to sky structure. Extended-coma modeling and independent exposures are needed for gas constraints.
4. **Pablo’s Galaxy.** Change the line center and background. The 8.586 µm signal depends on width and the continuum window. Test detector dithers separately before any physical interpretation.
5. **Earlier candidates.** Exact searches returned 382 previously indexed file sets at the December 18 F129 candidate and AT 2026anyj. No new indexed F129 placement or later transient visit was established. The [TNS report](https://www.wis-tns.org/object/2026anyj/discovery-cert) belongs to Phuong M. Cao, Anna Cao and Alex Cao. The December 15 decline remains the v25 measurement. Seek a continuous offset F129 visit or a later, registered transient epoch.

## Archive clocks

The snapshot was retrieved December 19, 2026 UTC. [Queries](sweep26.py) and [additional fields](more26.py) accompany a [frozen inventory](inventory26). The WFI01 image search for December 18–19 returned 209 acquisition prefixes, all present in the v25 WFI18 inventory. Detectors cover different sky at the same visit. A CAOM Roman December 19 release-field search returned zero rows. These searches are bounded and indexing can lag. No new post-v25 Roman acquisition was verified. The Cygnus products constitute additional measurements on December 18 exposures.

The Webb level-3 query used release MJD 61392–61394, adding cubes to the earlier imaging and spectra selection. Of 190 rows, 102 IDs appeared in v25, 98 had PUBLIC access and 16 had both PUBLIC access and an ID outside the earlier selection. Those 16 include 12 GO 8213 cubes, three M33-OFF images and one additional cube. Backgrounds and joint reductions can share exposure information. We used the three retrieved CH2-SHORT cubes. No new first-public release after the prior round was established by this comparison. Exclusive or scheduled records were excluded from measurement.

| Product group | Photon acquisition UTC | Selected creation date | CAOM observation release UTC |
| --- | --- | --- | --- |
| Roman 1089, Cygnus | 2026-12-18 02:32:52.693–05:19:45.653 | Dec 18 | 10:27:38.002–14:19:59.989 on Dec 18 |
| Webb 7119, Pegasus W | 2025-11-20 | 2026-10-17 | 2025-11-22 04:17:42.998 |
| Webb 7196, F277W control | 2025-11-23 to Dec 15 | 2026-10-12 | 2026-12-16 09:17:35.995 |
| Hubble 16916, ACS | 2022-06-27 | 2026-06-19 | 2022-09-28 |
| Webb 13145, science | 2026-11-05 | 2026-11-06 17:30:59.123 | 2026-11-06 17:25:08.996 |
| Webb 8213, combined target | 2025-12-17 to Dec 18 | 2026-09-29 08:20:59.209 | 2026-12-18 14:43:07.996 |

A CAOM observation timestamp may precede processing of the exact product. It does not establish the first public availability of that revision. The ledger records the retrieved version, context, dates and units when available. Coordinates for images refer to field or reference positions, with the extraction coordinates in the figure guide. All 62 inputs have SHA-256 checksums, including 59 MAST records across 46 observation IDs plus two JPL responses and one IRSA map. Each of the six range downloads has separate header and SCI byte-range hashes. startByte is inclusive and stopByte exclusive. Dynamic Horizons and IRSA response bytes can change between retrievals.

## Methods

**Roman.** Select 17 paired detector placements in program 1089. Inside 165″ of each F184 center select pointlike PSF fits with valid positive flux and errors, zero PSF, warning and secondary flags, and primary bits 0 and 1 clear. F213 requires 17 < AB < 21.5, S/N above 20 and nearest neighbor beyond 1″. Require a reciprocal 0.09″ F184 match and S/N above 10. Compare the median AB color −2.5 log₁₀(F184/F213) with selected F213 density. Vary the faint limit to 20.5, isolation to 1.5″, match to 0.05″ or require zero primary flags for matched sources. Spearman ranks are descriptive because fields overlap. Compare bilinear samples of the [SFD map](https://irsa.ipac.caltech.edu/applications/DUST/) in full-column E(B−V). This map has much coarser resolution and significant Galactic-plane limitations.

The separate repeat sample uses S/N above 20 in both bands inside an east/north square of ±80″, with the same basic flag and F213 isolation rules. Reproject ten ASDF images through each detector GWCS, interpolating a 41 × 41 coordinate grid to 0.11″ samples. Combine median stacks with flagged pixels masked and Gaussian smoothing for display. The PSF catalog measurements drive the colors. Keep the different dither and sky samples separate. Robust scatter throughout means 1.4826 times the median absolute deviation.

**Pegasus W.** Project FITS WCS to a north-up 0.10″ grid. For display, smooth toward a nominal 0.15″ Gaussian FWHM using assumed FWHM 0.034, 0.052, 0.095, 0.09 and 0.10″ for F090W, F150W, F277W, F606W and F814W. This approximate display match does not homogenize diffraction structure. Require smoothed finite support above 98% in both short filters. Exclude zero-valued Hubble gaps. Match catalog centroids reciprocally at 0.09″ and require finite total AB magnitudes. For inner and outer usable areas A and B, report n − (A/B)m and counting error √(n + (A/B)²m). The background can be nonuniform.

Hubble and F277W peak controls use compact F090W sources brighter than 24.8 AB and radius below 55″. A local peak must exceed the smoothed median by five robust scatter units and lie within 0.12″. For noise, draw 35,000 positions in the square with a fixed seed and exclude positions outside the two-band mask or within 0.45″ of the three NIRCam catalogs. Sum a 0.12″ aperture on each native grid after a 0.22–0.34″ median annulus. Use pixel solid angles or HST PHOTFLAM and PHOTPLAM for nJy. The five-scatter AB column is a scale for uncorrected aperture flux. Apertures overlap, faint undetected sources remain and no artificial-star completeness is claimed.

**IFUs.** Retain SCI samples with DQ zero, positive WMAP, positive finite ERR and usable flux. Integrate MJy/sr using PIXAR_SR in steradians. Use mean valid core brightness minus a median local background at 1.65–2.5 aperture radii, scaling by the full pixel count. Require 85% core and 60% annular coverage. At the comet use the moving-target reference and matching cube pixels on the separate nod. For the galaxy use the proposal target and two large connected background footprints. The on-target master-background combination and science-only reduction reuse photons.

A straight continuum connects sideband medians at 1.25–2.35 half-widths. Integrate residual Fν dν over the selected band. Test 16 angular offsets at 0.92″ for the comet and 1.26″ for the galaxy plus shifted wavelength windows. Compare absolute tails and robust scatter. The PRISM windows span many samples and the spectral controls sample different backgrounds. They provide empirical checks only. No aperture-loss correction, full covariance model or line-spread deconvolution was applied. The spectrum file stores wavelength in µm and flux in µJy for all radii. For the galaxy redshift hypothesis use Astropy Planck18. For the comet compare Horizons observer solutions with the legacy track at emitted TDB, interpolating Cartesian vectors between two-day samples.

## Credits

Parallax by Aaron South. Apache 2.0 applies to the project code. Retain [source terms](../SOURCES.md), mission acknowledgements, third-party notices and licenses. This work uses NASA Roman, NASA/ESA Hubble and NASA/ESA/CSA James Webb Space Telescope observations from the Mikulski Archive for Space Telescopes at STScI. Credit NASA, STScI, Caltech/IPAC, ESA, CSA and the respective teams including Webb PIs David Sand, Martin Cordiner and Jan Scholtz. [MAST acknowledgements](https://archive.stsci.edu/publishing/mission-acknowledgements) · [Hubble data DOI](https://doi.org/10.17909/qfev-qm94) · [SFD](https://doi.org/10.1086/305772) via NASA/IPAC IRSA · [NASA/JPL Horizons](https://ssd.jpl.nasa.gov/horizons/). New figures and numerical extracts are derived work. Retrieve original products from their providers.
