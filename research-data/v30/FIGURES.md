# Explore light, gas and gravity

Aaron South · [v30 ledger](README.md) · [Products and date evidence](products.csv) · [Rebuild latest](REBUILD.md)

## M51 · Can a color predict gas?

![M51 registered diagnostic](figures/m51.jpg)

Open **Gas**. Use **Model** on a phone. The 56″ fields share one sky grid. The circle 4.8″ west and 22.8″ north of center marks ICRS 202.467038°, +47.201333°. Toggle **No CO** to see the infrared signal before comparing contours. Roman shows F158, the geometric mean of F158 and F062, and F062. The center plate uses a redder-than-local color in yellow. Webb uses 21, 11.3 and starlight-corrected 7.7 µm. The contours show where CO crosses 75 and 150 K km/s at 1.5″. The cold tracer was measured years before these images.

Choose **7.7 µm**, then **Both**. The marked prediction moves toward the observed 109 but stays high. Choose sector **1** to see where adding Roman makes the error worse. Change **100 pc** and switch distance to see how the comparison broadens and the result weakens. The plot stays at the nominal display beam. **3D map** uses your distance. **Images** retains the earlier split and slider.

[Positions](sightlines.csv) → [sectors](sectors.csv) → [controls](robustness.csv) → [model](gas30.py) → [WCS](align30.py) → [PAWS](https://www.iram.fr/ILPA/LP003/30M%2BPDBI/1ARCSEC/) and [MAST](https://mast.stsci.edu/). NASA Roman 1089, Caltech/IPAC, STScI. NASA/ESA/CSA Webb 1783 and 3435. IRAM PAWS, Schinnerer, Pety et al.

## J1331 · Two very different clocks

![Hubble residual and Keck velocities](figures/j1331.jpg)

Open **Lens**. The ring is fitted, while A–D are measured light concentrations. Compare the 4″ residual with **Hubble**. The hole in the residual is the central subtraction mask. Choose **Motion** for Keck. On each side, the inner stars have the opposite line-of-sight sign to the outer stars. Change the assumed stellar mass per light and watch the mass left over change. In **Clocks**, change the mass sheet and return to the residual. Image positions remain the same. The modeled arrival times change. Choose a cosmology and visit **3D map**. Use the time slider to reveal the foreground lens before its more distant background source.

[Apertures](apertures.csv) → [rays](rays.csv) → [slit](slit.csv) → [model](lens30.py) → [Trick et al.](https://arxiv.org/pdf/1609.05477). NASA/ESA HST 11978 via MAST. Keck measurements from Dutton et al.

## Does the same structure repeat?

**Gas → Other fields** shows a second sky region. Toggle **Visit A** and **Visit B** at 24.17613°, +15.75080°. Exclude the changing edge and compare the bright rim. NASA/ESA/CSA Webb MIRI 8564, independent stretches of F1500W, F1280W, F560W over 47.7″. [Repeat measurements](repeat.csv) · [reprojection and controls](records30.py).

![First MIRI visit](figures/rim02.webp) ![Second MIRI visit](figures/rim04.webp)

Two more fields show the contrast between filamentary emission and point sources. Left, Webb GO 8527 F444W in red and green, F200W in blue at 350.25°, +58.20111° (47.7″). Right, Roman 1089 WFI09 F184/F087/F062 at 180.437°, −18.591° (4′). No shared distance assumed. [Filters, dates, credits and caveats](README.md).

![NIRCam ribbons](figures/ribbons.webp) ![Roman comparison](figures/south.webp)
