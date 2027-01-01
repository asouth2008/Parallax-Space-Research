# Field guide · Parallax v33

Aaron South · 1 January 2027 · [Research ledger](README.md) · [Exact files and dates](products.csv) · [Rebuild](REBUILD.md)

Open Explore, tap Model on narrow screens, and choose the controls below. Images are north up, east left. Colors are independent display stretches. Measurements use the calibrated data before display processing. UTC windows are acquisition times unless marked. All positions ICRS. Derived imagery by Parallax using the credited teams' public products under their [data terms](../SOURCES.md).

## Paths · Can four images tell time?

![The four paths around a lens](figures/rays.webp) ![Webb long band with masked cores](figures/long.webp)

7.2″ across at 26.792352917°, +46.511808333°. NASA/ESA/CSA Webb, STScI, NIRCam GO 9637, jw09637-o201_t001 on 29 Dec 2026. Red F356W, green and blue F150W. Bright cyan holes in the composite flag missing red data. Upper trio B, A, C from left to right. G is the diffuse center and D lies below it. Select **Rays** and rotate, then choose γ = 1.75, 2.00 or 2.25. The predicted A–D delay changes much faster than the inferred mass. **M31 halo** reuses v29's halo, stellar scale and distance. [Positions](sight.csv) → [fits](quad.json) → [calculation](rays33.py) → [MAST GO 9637](https://www.stsci.edu/jwst-program-info/program/?program=9637).

## Dragon · Test a flicker in a bright arc

![Abell 370](figures/cluster.webp) ![The Dragon](figures/wing.webp)

NASA/ESA/CSA Webb, STScI and GO 7345/9371 teams. NIRCam 86.4″ view at 39.97535417°, −1.57826667°. RGB F356W/F200W/F115W, jw07345-o101_t001, 29 Dec 2025. Box 26″ wide centered 15″ west and 24″ south. Peak 1 lies at 39.96916293°, −1.58498889°. Open **Dec 24** for jw09371-o001_t003 then **Dec 29**, F200W. Peak 1 is among the most sensitive to PSF and brightness corrections.

![Earlier](figures/wing0.webp) ![Later](figures/wing1.webp) ![Residual](figures/change.webp)

The final map shows local differences relative to robust scatter. Red brightens toward Dec 29 and blue fades, clipped at ±5 display units. [Peaks](peaks.csv) → [control windows](knots.csv) → [registration](dragon33.py) → [original records](products.csv).

## Rim · Remove the known object

![Optical and X-ray image](figures/shocks.webp) ![Webb MIRI](figures/dust.webp) ![HST](figures/opt.webp)

Each covers the same 36″ at 23.53193495°, +30.77457208°. Red Kitt Peak [S II] Oct 3 1996, green Hα Oct 11 1996 and blue Chandra soft flux (2000–06 mosaic). Then NASA/ESA/CSA Webb GO 9622 MIRI jw09622-o009_t004, Dec 20–21 2026, RGB F2100W/F1000W/F770W. Last NASA/ESA Hubble PHATTER GO 14610 visit 12, ACS F814W red and F475W blue, Aug 1 2017. White et al. host the optical, JVLA and X-ray data. JVLA filtered 20 cm and 6 cm maps have a 26 July 2012 header date and 2018 creation date. The 21 µm step is suspect. Use **Both SNRs** to distinguish the separate catalog centers. [Equal apertures](rim.csv) → [mask and offset trials](rim.json) → [method](rim33.py) → [Long et al.](https://arxiv.org/abs/1002.1839).

**M51 check** reuses the v31 central and northern composites, red continuum-subtracted F187N, green F2100W, blue PAWS CO. Center 202.469°, +47.195° and north 202.4617667°, +47.2107861°. The prior imagery retains [its original records](../v31/products.csv). [Integration windows](windows.csv) → [mask sensitivity](stress.csv) → [method](control33.py).

## Pulse · Separate visits from hypotheses

![Forecast low](figures/tile120.webp) ![Forecast high](figures/tile150.webp) ![Corrected background](figures/swap.webp)

NASA Roman, STScI and GO 1098, F129 WFI09. Left and middle show 28.8″ at 84.08734436°, −33.65730496°, r0109803001001001001 exposures 0267 and 0327, Dec 30 and 31 2026. Open **Time** to compare the frozen prediction with the later data. The 17.6″ median on the right centers the corrected v32 position between bright sources. No catalog detection there. [Series](series.csv) → [selection](series33.py) → [pixel controls](stamp33.py) · [coordinate audit](swap33.py). For each series ID append it to https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/ to retrieve the public parquet product. Roman 1.2.0, roman_0105.pmap. The calibrated frames use the matching _cal.asdf suffix.

![Polar field](figures/pole.webp)

NASA Roman GO 1042, WFI09 calibration. ICRS 268.193635°, +65.098620°, 86.4″, F184 red and F146 green/blue. r0104207004001002004 and r0104207004001003001, both 0001. Dec 31 2026 20:09:56.302 and 20:12:02.466. The comparison checks registration and sample selection. Do not interpret isolated colored pixels as a transient.
