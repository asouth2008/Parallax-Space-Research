# Parallax v23 through its figures

These figures come from the same checked-in evidence as the interactive atlas. Each caption tells you what you can conclude from the picture and what you need the measurements for.

## Compare filters on the same target

![Three Webb MIRI bands at the same field and scale, with the MZS-1 candidate’s 3-arcsecond aperture circled](figures/ngc602-three-bands.png)

**NGC 602, MZS-1** at **RA 22.349571°, Dec −73.554196° (ICRS)**. Look inside the fixed orange circle: the feature stands out in the longer-wavelength bands. These images use separate display stretches. The actual background-subtracted brightness at 15 and 25.5 µm was **2.31 and 9.80 MJy/sr** in the 3″ aperture at approximately matched 1″ resolution. Neither the image nor these measurements count embedded stars.

[See the field in color at ESA/Webb](https://esawebb.org/images/comparisons/potm2612/) · [Measurements and filter details](README.md#research-ledger) · [Measurement code](measure23.py) · [Evidence](evidence23)

*Derived display grids from NASA/ESA/CSA Webb MIRI, program 2662, via STScI MAST. Display stretches, crosshairs, and aperture: Parallax.*

## Check what looks like a fade

![Roman comparison bars: crowded targets appear to fade more often with a large aperture, but the groups are close with a fitted point-source image](figures/roman-crowding-control.png)

A **0.4″ aperture** counts the light in a circle, where nearby stars can contribute. **PSF fitting** uses the expected shape of a point source to estimate its brightness. In this Roman control field, the crowded and isolated groups differed by about **5.4 percentage points** with the larger aperture, and by only **0.16 points** with PSF fitting. That shows why the method matters; it does **not** rule out variability in the Brick.

[Relative light curves](relative23.csv) · [Control code](controls23.py) · [Selection and scope](README.md#research-ledger) · [Roman archive](https://mast.stsci.edu/search/docs/?urls.primaryName=roman_wfi_api)

*NASA Roman WFI, program 1008, via STScI MAST. The plotted rates use the archived signal-to-noise–matched analysis.*

## Track the same pair from two viewpoints

![Predicted separation of Barnard’s star and a background source, from Earth and from the center of mass of the Solar System](figures/barnard-observer-track.png)

**Barnard’s star and Gaia DR3 4472836292758713216.** Around the predicted **27 September 2035** alignment, Earth’s changing viewpoint makes the pair appear about **350 milliarcseconds** apart at the closest point. From the Solar System’s center of mass the separation is about **894 milliarcseconds** at that instant. These are modeled lines of sight, not an observed event or a close physical encounter.

[Model tracks and source parameters](evidence23) · [Assumptions and cross-check](README.md#research-ledger) · [Gaia DR3](https://www.cosmos.esa.int/web/gaia/data-release-3)

*Gaia data: ESA and DPAC. Projection and figure: Parallax.*

## Spot an instrument effect

The atlas’s **Star at the edge** study marks where a larger measurement circle extends outside a Webb camera window. At a 1″ radius in F410M, the smallest window covers only **66.1%** of the intended aperture. This can look like fading even when the comparison at 0.28″ agrees within 1%.

[Open the atlas](../../parallax/Parallax-v23.html) · [Calibration methods and result](README.md#research-ledger) · [STScI Webb program 12537](https://www.stsci.edu/jwst-program-info/download/jwst/pdf/12537/)

[Follow another evidence chain](../EVIDENCE.md) · [Download v23](https://github.com/asouth2008/Parallax-Space-Research/releases/tag/parallax-v23-data)
