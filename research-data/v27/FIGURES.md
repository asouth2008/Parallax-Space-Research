# Parallax v27 · Six interactive studies

**Aaron South · December 19, 2026** · [Open offline viewer](../../parallax/Parallax-v27.html) · [Methods](README.md) · [Primary product IDs and SHA-256](products.csv) · [Rebuild latest](REBUILD.md)

## Cygnus

![Roman detector outlines and median infrared color beside optical probes at the same scale](figures/cygnus.svg)

**Cygnus depth** opens at ICRS 314.55000°, +43.79000°. Select West for 312.83000°, +44.26600°. Select any point for a Gaia identifier, location, extinction, distance bounds and Roman raw-match status. The outlines are MAST F184 detector edges. Analysis uses the intersection with F213 and assigns overlap only once. Dim or absent cells are not necessarily empty sky.

| Measurement | East | West |
| --- | ---: | ---: |
| Usable geometric area, arcmin² | 512.74 | 121.95 |
| Cells with ≥95% area, 2′ square | 86 | 19 |
| Color vs density, Spearman ρ | −0.937 | −0.140 |
| Brighter cut at F213 = 20.5 | −0.938 | −0.093 |
| Omit one 6′ region at a time | −0.952 to −0.924 | −0.315 to +0.279 |
| XP median below 650 pc | 0.0652 (47) | 0.0604 (12) |
| XP median at 650–950 pc | 0.2559 (26) | 0.5783 (8) |
| XP median at 950–2,000 pc | 1.1606 (31) | 1.8571 (9) |

The most useful change is smaller than the raw medians suggest. Matching eastern stars in temperature, surface gravity and brightness gives a near-minus-foreground median **+0.0928** in native XP units, with 15 of 16 pairs positive. The 16–84% cell bootstrap interval is +0.0835 to +0.1243. Matching within the same 6′ region leaves five pairs, all positive, median +0.1207. Only two eastern pairs support a comparable near-to-background test. In the west, excluding two listed young-star positions lowers the near median from 0.5783 to 0.3283. The broad rise is compatible with dust near the association. Its distance and shape remain unresolved.

The IPHAS model increases from 1 to 3 kpc in all four occupied east and three west voxels, by median 0.98 and 1.20 mag. The coarse spatial support and a cumulative map model make this a consistency check only.

**Missing stars** explains why it is risky to interpret the two maps as the same population. Of 252 XP stars, 240 have a raw F213 match, 238 with the saturation bit. Zero pass the clean two-band selection. In the eastern field at F213 = 17–19 AB, Gaia recovers 1,746 of 6,625 stars bluer than 0.2 mag but 0 of 1,438 at or above 0.2 mag. A zero match fraction is a selection limit.

[Stars](stars.csv) · [Cells](cells.csv) · [Distances](slices.csv) · [Matched pairs](pairing.csv) · [Spatial controls](blocks.csv) · [Registered positions](registered.csv) · [IPHAS](iphas.csv) · [Method](cyg27.py) · [Block checks](blocks27.py) · [Inventory and polygons](inventory27) · [Roman at MAST](https://mast.stsci.edu/search/roman/) · [XP](https://dc.zah.uni-heidelberg.de/tableinfo/xpparams.main) · [Kuhn et al.](https://arxiv.org/abs/2006.08622)

## Pegasus W and WASP-4 b

![Recovery in two regions and a held-out timing test](figures/controls.svg)

**Recovery test** uses the Pegasus W center 358.312428°, +22.102411° and the 30–60″ comparison ring. At F090W = F150W = 28.5 AB the same 733 of 800 trials pass in each area. At 29.5 AB the center yields 581 and the annulus 635, a difference of −6.75 ±2.13 percentage points in the simple binomial approximation. At 4σ the difference is −4.63 points and at 6σ it is −12.63. Changing the injected color to +0.6 gives 608 and 670 at 5σ. This check concerns peak detectability. Membership and star-formation history remain open.

[Recovery by band](recovery.csv) · [Trial locations, outcome masks and PSFs](trials.npz) · [Method](inject27.py) · [GO 7119](https://www.stsci.edu/jwst/science-execution/program-information?id=7119)

**Transit clock** uses WASP-4 b, TIC 402026209 at 353.562915°, −42.061779°. The 113 measured events give a median depth of 2.615% versus −0.006% at 116 off-phase controls. Training on 2018–2023 gives a local period of 1.338230940 d. The 39 held-out 2026 events arrive a median 8.2 s later than that fit, with a 16–84% interval of −6.8 to +27.4 s. SAP gives +10.5 s, the changed shape +16.3 s and a fit only through 2020 gives −42.2 s. This is a baseline-sensitive prediction test. No new orbital decay claim follows.

[Individual times](events.csv) · [Off-phase measurements](control.csv) · [Method](clock27.py) · [TESS](https://archive.stsci.edu/missions-and-data/tess) · [Reference record](https://ui.adsabs.harvard.edu/abs/2025PSJ.....6..300W/abstract)

## MIRI

![Aperture flux and reference slope alongside on-source and off-source spectral windows](figures/infrared.svg)

**Infrared slope** marks 26.648938°, +49.245240° on both aligned grids. Each image below covers 9.68″ with north up, east left. Brightness stretches differ. Credit NASA/ESA/CSA Webb, STScI and GO 9294, PI Tim Cunningham. Parallax registration and display by Aaron South’s project.

| F770W | F1800W |
| --- | --- |
| ![7.7 µm registered crop](figures/n7.7.jpg) | ![18 µm registered crop](figures/n18.jpg) |

At 56.586 pc (56.320–56.880), the four native 1.2″ aperture flux densities are 76.99 ±0.53, 106.04 ±1.01, 137.38 ±0.99 and 156.13 ±1.94 µJy. The endpoint ratio is 2.03 ±0.03 from blank scatter, compared with 2.01 after approximate resolution matching. A 7.7 µm normalized Rayleigh–Jeans extrapolation is lower than the 18 µm observation by a factor of 11.08. The sequence spans 79 minutes and the long-wave background is structured. A mechanism cannot be identified from these measurements.

[Photometry](photometry.csv) · [Registered pixels](miri.npz) · [Method](miri27.py) · [GO 9294](https://www.stsci.edu/jwst/science-execution/program-information?id=9294)

**Hydrogen test** at 20.428040°, +13.349469° evaluates a radius of 0.39″, about 2.92 proper kpc in Planck18. At 5.794081 µm, mean residual +12.21 µJy is smaller than the 20.36 µJy control scatter. Nine of 31 shifted windows equal or exceed it. The science-only cube gives +11.75 µJy. Four genuinely off-target extractions give +58.52, +53.12, +20.94 and +22.31 µJy. Choose Sky 1–4 for their exact centers. Doubling the combined window half-width gives +5.86 µJy. The candidate line fails the background test.

[Windows](windows.csv) · [Full extracted channels](channels.npz) · [Method](line27.py) · [GO 7457](https://www.stsci.edu/jwst/science-execution/program-information?id=7457) · [Redshift inputs](https://doi.org/10.1093/mnras/stad2647)
