# Parallax research data

## January 1, 2027 · v33

[Illustrated paths](v33/FIGURES.md) · [Research ledger](v33/README.md) · [Rebuild latest](v33/REBUILD.md) · [Full database](https://github.com/asouth2008/Parallax-Space-Research/releases/download/parallax-v33-data/Parallax-v33.sqlite) · [Release pins](v33/RELEASE.json)

- [Four images](v33/figures/rays.webp) → [positions](v33/sight.csv) → [delay model](v33/rays33.py) → [M31 foreground](v33/screen.csv)
- [Abell 370](v33/figures/wing.webp) → [residuals](v33/peaks.csv) → [controls](v33/knots.csv)
- [M33](v33/figures/shocks.webp) → [X-ray, optical and radio comparison](v33/rim.csv) · [M51 mask test](v33/stress.csv)
- [Roman correction](v33/swap.json) → [coordinate audit](v33/swap33.py) · [separate forecast](v33/series.csv) · [Source IDs](v33/products.csv)

Join the two v33 parts in a fresh location using `python3 research-data/v33/join33.py ../Parallax-v33.sqlite`. Keep all earlier versions. The v32 Roman small aperture and comparison star differ by 32.13″. The same-object conclusion is withdrawn.

## December 30, 2026 · v32

[Illustrated paths](v32/FIGURES.md) · [Research ledger](v32/README.md) · [Rebuild v32](v32/REBUILD.md) · [Full database](https://github.com/asouth2008/Parallax-Space-Research/releases/download/parallax-v32-data/Parallax-v32.sqlite) · [Release pins](v32/RELEASE.json)

- [Illumination](v32/figures/wave22.webp) → [registration](v32/plates.json) → [tile scores](v32/tiles32.csv) → [model](v32/angles32.py)
- [Curved group](v32/figures/long.webp) → [redshifts](v32/counterparts.csv) → [apertures](v32/colors32.csv) → [distance test](v32/depth32.py)
- [M51 spectrum and folds](v32/flow.json) → [positions](v32/gas32.csv) → [disk control](v32/flow32.py)
- [M33](v32/figures/tri.webp) → [sector check](v32/shell.csv) · [Roman outlier](v32/checksouth.csv) · [Original products](v32/products.csv)

The complete SQLite database is also included in the research ZIP. To use the tracked parts run `python3 research-data/v32/join32.py sky.sqlite` from the repository root. Parallax by Aaron South.

## December 29, 2026 · v31

[Visual guide](v31/FIGURES.md) · [Research ledger](v31/README.md) · [Rebuild v31](v31/REBUILD.md) · [SQLite](v31/sky.sqlite) · [Release pins](v31/RELEASE.json)

From light to distance and motion. Five Webb epochs, the M51 hydrogen excess and its northern control, a two-band return to a reported transient and a curved group in UDS. Follow each observation back to [its source](v31/products.csv).

## December 2026 · v30

[Research ledger](v30/README.md) · [Figures](v30/FIGURES.md) · [Full SQLite](v30/sky.sqlite) · [Products](v30/products.csv) · [Rebuild v30](v30/REBUILD.md) · [Hashes](v30/RELEASE.json)

[Version 30 release](https://github.com/asouth2008/Parallax-Space-Research/releases/tag/parallax-v30-data) · Aaron South · Sky-data.zip remains unchanged.

## December 2026 · v29

[Research ledger](v29/README.md) · [Figures](v29/FIGURES.md) · [Full SQLite](v29/sky.sqlite) · [Products](v29/products.csv) · [Rebuild v29](v29/REBUILD.md) · [Hashes](v29/RELEASE.json)

[Version 29 release](https://github.com/asouth2008/Parallax-Space-Research/releases/tag/parallax-v29-data) · Aaron South · The original Sky-data.zip is unchanged.

## December 2026 · v28

[Light paths and model tests](v28/README.md) · [Rebuild v28](v28/REBUILD.md) · [Figures](v28/FIGURES.md) · [Full SQLite](v28/sky.sqlite) · [Product ledger](v28/products.csv) · [Checksums](v28/RELEASE.json)

Use the [v28 release](https://github.com/asouth2008/Parallax-Space-Research/releases/tag/parallax-v28-data) for Aaron South’s viewer and the cumulative science archive. The original Sky-data.zip remains compatible. The new path view joins earlier object identities to observed, inferred and projected states.

## December 2026 · v27

[Six interactive studies](v27/FIGURES.md) · [Rebuild v27](v27/REBUILD.md) · [Full SQLite](v27/sky.sqlite) · [Product ledger](v27/products.csv) · [Methods](v27/README.md) · [Checksums](v27/RELEASE.json)

Use the [v27 release](https://github.com/asouth2008/Parallax-Space-Research/releases/tag/parallax-v27-data) for the viewer and cumulative research ZIP. The observation ZIP is unchanged.

## December 2026 · v26

[Six interactive studies](v26/FIGURES.md) · [Rebuild v26](v26/REBUILD.md) · [Full SQLite](v26/sky.sqlite) · [Products](v26/products.csv) · [Measurements](v26/README.md) · [Checksums](v26/RELEASE.json)

The viewer and cumulative research ZIP are in the [v26 release](https://github.com/asouth2008/Parallax-Space-Research/releases/tag/parallax-v26-data). Use the original Sky-data.zip unchanged. Earlier methods below reproduce their own versions.

## December 2026 · v25

[View six studies](v25/FIGURES.md) · [Methods and checks](v25/) · [Measurements](v25/photometry.csv) · [Products](v25/products.csv) · [SQLite](v25/sky.sqlite) · [Checksums](v25/RELEASE.json)

## December 2026 · v24

[Start with the figures](v24/FIGURES.md) · [Research ledger and rebuild](v24/) · [69 products with exact timestamps and SHA-256](v24/products.csv) · [Database](v24/sky.sqlite) · [Checksums](v24/RELEASE.json)

New here? Start with the [visual evidence guide](v23/FIGURES.md) or [follow a finding back to its data](EVIDENCE.md). The versioned folders below keep the original archive paths and methods intact.

## One field, five filters

![Five Roman cutouts centered on the same Abell 3128 galaxy, from F062 to F213](v22/research/log/images/A.png)

**Abell 3128, candidate A.** All five panels show the same small patch of sky. Look just above the bright central galaxy in the right-hand panels to find the northern feature recorded as A-N. The display stretch varies by panel, so compare the [measurements](v22/research/log/contrast.csv), not the apparent brightness of the thumbnails. This is a candidate, not a confirmed lens. *Roman WFI, program 1061: NASA, STScI, Caltech/IPAC, via MAST. Cutouts and labels: Parallax.*

[Open the finder notes and exact coordinates](IMAGE-GUIDE.md#abell-3128-one-field-five-filters) · [Original Roman field](https://www.stsci.edu/contents/media/images/01M8PR7VW15VN734N59F9GHHET)

## Explore the data

- [v23 research ledger, database and measurements](v23/) · [Offline atlas](../parallax/Parallax-v23.html)
- [v22 database, images, methods, and archive inputs](v22/)
- [Roman observation catalogs](v22/observation-catalogs/) and [source credit and reuse](SOURCES.md)
- [Hebe wavelength check](hebe.md) and [visual evidence guide](IMAGE-GUIDE.md)
