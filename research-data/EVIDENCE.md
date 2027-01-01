# Follow the evidence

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

## New in v30 · December 20

[Visual guide](v30/FIGURES.md) · [Rebuild v30](v30/REBUILD.md)

- [M51 field](v30/figures/m51.jpg) → [withheld predictions](v30/sightlines.csv) → [spatial controls](v30/robustness.csv) → [method](v30/gas30.py) → [products](v30/products.csv).
- [J1331](v30/figures/j1331.jpg) → [images](v30/apertures.csv) → [light paths](v30/rays.csv) and [stellar motions](v30/slit.csv) → [method](v30/lens30.py) → [source paper](https://arxiv.org/pdf/1609.05477).
- [Webb return](v30/repeat.csv) · [Roman coverage](v30/coverage.csv) · [Full record and limitations](v30/README.md).

## Earlier v29 · December 19

[Velocity field](v29/figures/flow.jpg) → [tracers](v29/tracers.csv) → [matched pairs](v29/pairs.csv) → [poles](v29/poles.csv) → [satellite forces](v29/forces.csv). [M51 comparisons](v29/FIGURES.md) → [color grid](v29/lanes.csv). [Roman clock](v29/figures/phase.jpg) → [transfer test](v29/phase.csv) → [methods and sources](v29/README.md). [Rebuild v29](v29/REBUILD.md)

## Earlier v28 · December 19

[Orion knots](v28/FIGURES.md#orion) · [Jupiter and a quasar](v28/FIGURES.md#a-foreground-test) · [M31 motion trials](v28/gravity.csv) · [Rebuild v28](v28/REBUILD.md)

Follow the [scientific argument](v28/README.md) through [motion forecasts](v28/epochs.csv), [controls](v28/registration.csv), [contact times](v28/contacts.csv), [spectral windows](v28/lines.csv) and [encounter sensitivity](v28/sensitivity.csv). Each [input record](v28/products.csv) includes a checksum. [Replay the models offline](v28/audit28.py).

## Earlier v27 · December 19

[Cygnus depth and selection](v27/FIGURES.md#cygnus) · [Injection and transit tests](v27/FIGURES.md#pegasus-w-and-wasp-4-b) · [Infrared fluxes and line controls](v27/FIGURES.md#miri)

Trace [Gaia distances](v27/stars.csv), [registered stars](v27/registered.csv), [recovery fractions](v27/recovery.csv), [transit times](v27/events.csv), [MIRI apertures](v27/photometry.csv) and [line controls](v27/windows.csv) through the [methods](v27/README.md) to [source records and hashes](v27/products.csv). [Rebuild v27](v27/REBUILD.md)

## Earlier v26 · December 19

[Cygnus](v26/FIGURES.md#cygnus) · [Pegasus W](v26/FIGURES.md#pegasus-w) · [3I/ATLAS](v26/FIGURES.md#3iatlas) · [Pablo’s Galaxy](v26/FIGURES.md#pablos-galaxy)

Follow [Roman placements](v26/placements.csv), [repeat matches](v26/matches.csv), [Webb colors](v26/cmd.csv), [depth tests](v26/depth.csv) and [spectral apertures](v26/apertures.csv) back to the [source records](v26/products.csv). [Rebuild v26](v26/REBUILD.md)

## Earlier v25 · December 19

[AT 2026anyj and SN 2026ahvu](v25/FIGURES.md#two-objects-in-the-ngc-1433-field) · [AT 2026aobq](v25/FIGURES.md#an-apparent-rise-near-a-bright-star) · [Candidate on three detectors](v25/FIGURES.md#one-sky-position-on-three-detectors) · [Pegasus W](v25/FIGURES.md#pegasus-w) · [Skyfire lines](v25/FIGURES.md#skyfire) · [Products](v25/products.csv)

## New in v24 · December 19

[Roman F129 candidate and detector test](v24/FIGURES.md#one-dip-three-detector-frames) · [Two sides of NGC 5195](v24/FIGURES.md#opposite-sides-of-ngc-5195) · [Antennae and R136](v24/FIGURES.md#scale-and-coverage) · [Webb and Gaia](v24/FIGURES.md#webb-and-gaia) · [Access limits and null results](v24/README.md) · [Exact inputs](v24/products.csv)

Start with a [figure you can inspect](v23/FIGURES.md), then follow the measurements, method, and original observations. The **published snapshots stay in their original layout** so the rebuilds and references still work.

## See the same sky in different ways

- **Two telescopes, same field:** [Webb and Roman in Orion](IMAGE-GUIDE.md#orion-same-field-two-telescopes) → [alignment and source notes](v22/research/log/Methods.md). Matching the stars puts both views on the same patch of sky. Different filters and resolution mean the comparison alone does not measure motion.
- **One patch in different filters:** [Webb’s three-band view of MZS-1](v23/FIGURES.md#compare-filters-on-the-same-target) → [calibrated measurements and limits](v23/README.md#research-ledger) → [measurement code](v23/measure23.py) → [ESA/Webb source view](https://esawebb.org/images/comparisons/potm2612/).
- **Five filters around a possible lens:** [Roman cutouts in Abell 3128](IMAGE-GUIDE.md#abell-3128-one-field-five-filters) → [positions](v22/research/log/feature.csv), [separations](v22/research/log/pair.csv) and [measured contrasts](v22/research/log/contrast.csv) → [archive methods](v22/research/log/Methods.md) → [Roman program 1061](https://www.stsci.edu/contents/media/images/01M8PR7VW15VN734N59F9GHHET). Similar distances from the center do not confirm a lens.

## Follow a target and test a change

- **Locate the changing light:** [L20186 marked across time](IMAGE-GUIDE.md#large-magellanic-cloud-marking-the-same-source-over-time) → [difference-image code](v22/research/cosmos/difference.py) → [time-series methods](v22/research/photometry/Methods.md). Subtracting the faint view from the bright one helps locate where the light changed; it does not settle the source’s period.
- **Check whether the measurement is fooling us:** [Roman crowding comparison](v23/FIGURES.md#check-what-looks-like-a-fade) → [relative star measurements](v23/relative23.csv) → [control script](v23/controls23.py) → [Roman product IDs in the ledger](v23/README.md#research-ledger). The result warns against calling a fade from one aperture measurement.
- **Check whether the camera missed part of the light:** [C26202 and the edge of the camera window](v23/FIGURES.md#spot-an-instrument-effect) → [measurement code](v23/measure23.py) → [Webb calibration program 12537](https://www.stsci.edu/jwst-program-info/download/jwst/pdf/12537/). An aperture partly outside the recorded field can bias the total.
- **Check whether a repeat observation really covers the target:** [Brick and Sagittarius B2 footprint audit](v23/README.md#research-ledger) → [query and polygons in the v23 evidence](v23/evidence23) → [MAST association for the apparent September overlap](https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/r01054_p_v01002001003006_267m27x50y33_f213_asn.json). A mosaic outline is not proof that its contributing detectors covered the target.

## Connect a measurement to time and distance

- **Trace an apparent path:** [Barnard’s star from two viewpoints](v23/FIGURES.md#track-the-same-pair-from-two-viewpoints) → [sampled model paths and assumptions](v23/evidence23) → [Gaia DR3](https://www.cosmos.esa.int/web/gaia/data-release-3).
- **Predict a timed event:** [Earth and Earth–Moon perihelion](v23/README.md#research-ledger) → [ephemeris request and checks](v23/evidence23) → [JPL Horizons](https://ssd.jpl.nasa.gov/horizons/).
- **Connect light to the distant universe:** [J0100+2802’s infrared color](v23/README.md#research-ledger) → [aperture measurements and tests](v23/evidence23) → [Webb program 6827](https://www.stsci.edu/jwst-program-info/download/jwst/pdf/6827/). See also the smaller [Hebe wavelength check](hebe.md).

[Open the atlas](../parallax/) · [Reproduce v23](v23/README.md#reproduction-and-access) · [Source credit and reuse](SOURCES.md)
