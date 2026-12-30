# A guide to light paths · Parallax v32

Aaron South · 30 December 2026 · [Open the release](https://github.com/asouth2008/Parallax-Space-Research/releases/tag/parallax-v32-data) · [Research ledger](README.md) · [Product IDs and UTC dates](products.csv)

Open Parallax-v32.html and choose Explore. On phones, use **Model** for the controls. North is up and east left on the sky cuts. The 3D map uses Galactic coordinates and a logarithmic radius. Turn the map by dragging. The time slider limits which light can reach Earth in the chosen interval.

## 1 · Which way does the light move?

![Greebo October 7](figures/wave22.webp) ![Greebo October 21](figures/wave23.webp)

Webb GO 8527 F444W at 350.250000°, +58.201111°. Both squares span 56″. Compare the sloping filaments near the center against the stars. Choose **Blink**, then **Vectors**. The cyan best shift points farther south than a radial prediction would. Pick **Sheet** and turn the local plane. Change the distance, then the assumed arrival of the direct flash. The plane is a conditional construction. The front travels through different grains.

![Maki before](figures/wave37.webp) ![Luna before](figures/wave43.webp)

Maki at 347.675°, +59.921861° and Luna at 350.8625°, +56.830833°, Dec 15, 2025. Switch to their Dec 28 views inside Waves. Luna is where the same radial prescription fails. The colors represent intensity at a single wavelength and each field has its own stretch. NASA/ESA/CSA Webb, STScI, Peek and collaborators. [Tiles](tiles32.csv) → [scores](rays.json) → [image registration](rays32.py) → [observation status](status.csv).

## 2 · A curve becomes a depth test

![Roman F146](figures/wfi.webp) ![Hubble 2011 direct](figures/F140W.webp)

![Webb broad bands](figures/long.webp) ![Webb medium bands](figures/medium.webp)

10.48″ at 34.39970°, −5.19500°. Read from left to right along the chain. Roman F146, Hubble F140W, Webb F444W/F200W/F090W and F360M/F210M/F140M, longest wavelengths in red. Select each of A–D in **Layers** for positions and **Depth** for fit ranges. Try the two possible foreground centers under **Ring**. The white circle is a prediction for a trial velocity dispersion. Open the known J1331 comparison before interpreting the ring.

![Slitless dispersed image](figures/G141.webp)

Hubble G141, UDS-06 detector light resampled using its image WCS. Streaks overlap in slitless spectra. Do not use this as a map of where emission lines originate. The redshifts use published joint fits. NASA Roman, STScI, Caltech/IPAC, NASA/ESA Hubble, 3D-HST and NASA/ESA/CSA Webb programs 1837 and 7814. [Positions](counterparts.csv) → [colors](colors32.csv) → [method](depth32.py) → [3D-HST](https://archive.stsci.edu/hlsp/3dhst).

## 3 · Spin without guessing the near side

In **Spin CO**, the gold circle marks 202.467038°, +47.201333°. Look at the spectrum, compare the disk and residuals, then flip which edge lies closer. Reversing this assumption changes the inferred spin sense. Compare the mass estimate at 17° and 27° and follow the Paα link back to those same sightlines. IRAM PAWS, Schinnerer, Pety and colleagues. [Sightlines](gas32.csv) → [held sectors](flow.json) → [extraction](velocity32.py) → [archive](https://www.iram.fr/ILPA/LP003/30M%2BPDBI/1ARCSEC/).

## 4 · Does the rim close?

![M33 MIRI overview](figures/tri.webp) ![Rim at 7.7 microns](figures/rim770w.webp)

![Rim at 10 microns](figures/rim1000w.webp) ![Rim at 21 microns](figures/rim2100w.webp)

Webb 9622, M33, 23.531935°, +30.774572°. The 60.08″ overview uses F2100W/F1000W/F770W in RGB. The three details span 32.08″, smoothed to a nominal .95″ beam. In **Fields**, cyan sectors beat the average of two flanking annuli. Try the stricter both-sides test in the table. Watch the background step at 21 µm. NASA/ESA/CSA Webb and the GO 9622 team. [Ring sectors](shell.csv) → [test](arc32.py) → [MAST](https://mast.stsci.edu/).

![Roman F129 three times](figures/south.webp)

**Roman check** changes fields. This 84.88″ square at 84.071088°, −33.599572° shows exposures 0001, 0041, 0049 in RGB from the same Dec 29 placement. Click Model to see why the largest aperture change fails a catalog comparison. NASA Roman, STScI, Caltech/IPAC, 1098. [Apertures](south.csv) → [catalog checks](checksouth.csv) → [method](checksouth32.py). All stretches, overlays and analyses by Parallax. [Source terms](../SOURCES.md).
