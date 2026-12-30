# Parallax v31 · A visual field guide

Aaron South · [Ledger, controls and credits](README.md) · [Product links and hashes](products.csv) · [Rebuild](REBUILD.md)

All images are registered in ICRS with north up and east left. Black gaps indicate masked pixels or missing coverage. The atlas marks the measurement locations. Use **Model** to open its controls on a phone.

## 01 · A moving brightness pattern

| Dec 15, 2025 | Dec 28, 2025 | Later less earlier |
|---|---|---|
|![Dec 15](figures/dust49.webp)|![Dec 28](figures/dust50.webp)|![Difference](figures/change.webp)|

Webb GO 8527 · F444W · 350.250000°, +58.201111° · 56″. The gold edge brightened and the blue edge faded. The residual image masks stars using F200W. With the 1680 flash at 3.4 kpc a perpendicular sheet predicts 0.974″, while 0.24″ tracks the pattern better. Tap **Echo → 3D → 1950** to move the inferred surface to the foreground. [Positions and scores](light.json) · [Spatial checks](direction.csv) · [Method](echo31.py)

*NASA/ESA/CSA Webb, STScI and J. Peek et al.*

## 02 · The two footprints in M51

| Position | Paα proxy | 21 µm | CO(1–0) |
|---|---|---|---|
|202.469°, +47.195°|![Central excess](figures/mpa.webp)|![Central warm dust](figures/mhot.webp)|![Central CO](figures/mgas.webp)|
|202.4617667°, +47.2107861°|![Northern excess](figures/npa.webp)|![Northern warm dust](figures/nhot.webp)|![Northern CO](figures/ngas.webp)|

56″ per panel. Each image has its own stretch. Open **M51 → Support** for the common sky diagram. The Paα excess at 202.467038°, +47.201333° is strong, while the redder Roman color tracks the gas more directly in the northern offset comparison. The scale conversion changes with distance. [Band support](footprint.csv) · [Matched controls](displaced.csv) · [Method](lanes31.py)

*NASA Roman, STScI, Caltech/IPAC, program 1089. NASA/ESA/CSA Webb, STScI, programs 1783 and 3435. IRAM PAWS, Schinnerer and Pety et al.*

## 03 · A brighter return

| F158 Nov 7 | Dec 7 | Dec 22 | F087 Dec 6 | Dec 22 |
|---|---|---|---|---|
|![Early](figures/a11-07158.webp)|![December](figures/a12-07158.webp)|![Later](figures/a12-22158.webp)|![Blue early](figures/a12-06087.webp)|![Blue later](figures/a12-22087.webp)|

AT 2026aobq, ICRS 264.343789°, +73.128312° at center. Each image spans 8.88″. Bright diffraction structure is the reason to check different detector placements. Select **Returns → Clock** to contrast this with 64 newly available samples of the same visit at a different target. [AT measurements](epochs.csv) · [Clock measurements](forecast.csv) · [Method](returns31.py)

*NASA Roman, STScI, Caltech/IPAC, programs 1084 and 1098. Transient reported by Cao, Cao and Cao.*

## 04 · Is a curved group one object?

| Roman · 52.88″ | Webb · same field | Webb detail · 12.16″ |
|---|---|---|
|![WFI](figures/uds.webp)|![PRIMER](figures/primer.webp)|![Curved group](figures/arc.webp)|

34.400000°, −5.200000°. The bent group is just right of center near the top. Select **Deep → Arc**. From left to right, A–D have F444W/F200W ratios of 3.31, 0.77, 1.66 and 0.51. Different colors challenge an identical-copy explanation. Spectra are needed. [Apertures with sky positions](knots.csv) · [Method](arc31.py) · [Field controls](deep.csv)

*NASA Roman, STScI, Caltech/IPAC, program 1400. NASA/ESA/CSA Webb, STScI and the PRIMER team, GO 1837. All derived renderings by Parallax.*
