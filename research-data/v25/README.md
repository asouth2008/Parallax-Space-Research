# Parallax v25 · A change in brightness

**Aaron South · December 19, 2026** · [Open the atlas](../../parallax/Parallax-v25.html) · [Inspect the figures](FIGURES.md) · [Products and timestamps](products.csv) · [Measurement table](photometry.csv) · [Release manifest](RELEASE.json)

Download Parallax-v25.html and open locally. Choose **Field research**. Use the epoch buttons or Blink epochs to compare registered images at the marked position. Move the control window in Three detectors. Select an aperture or a color threshold in Pegasus W. Select a line in Skyfire to compare a prediction with the measured spectrum. Locate returns to the cumulative 3D light-travel view. The map now has 10,853 entries. The candidates with unknown distances remain sightlines only.

## Research ledger

- **AT 2026anyj** faded between the November detection and a December 15 Roman observation. The change survives a larger aperture and shifted background. The remaining December light is less secure. Obtain another registered observation to estimate the baseline. The original report belongs to Phuong M. Cao, Anna Cao and Alex Cao.
- **AT 2026aobq** shows a rise in archival data. Strong off-target residuals near a diffraction pattern limit its precision. A later, rotated exposure would be valuable. The reporting team and their original measurements are linked in [Figures](FIGURES.md).
- **The December 18 candidate** also changes on two other detectors in earlier December data. Repeat F129 with a new placement and enough continuous time to test recurrence. No transit, period, host or independent F129 event is established.
- **Pegasus W** has more central two-band matches than predicted by the surrounding annulus. Brightening the selection threshold weakens that result. Test completeness with artificial stars before interpreting populations.
- **Skyfire** links three measured NIRSpec line systems to cosmic ages. Alternative cosmology and the weaker Hβ line quantify the limits. These were selected spectra, not a blind search for new galaxies.
- **SN 2026ahvu** supplies a grating overlap check at a different position in the same galaxy field. Its classification cannot be applied to AT 2026anyj.

## Timing and scope

The frozen release builds on the exact v24 files. [Inventory](inventory25) stores 1,848 returned Roman file sets across three sightlines and a separate WFI18 image search for December 12–19. All 1,561 WFI18 acquisition prefixes in that search are also present in v24's WFI01 acquisition inventory. The two detectors view different sky. We do not count these as extra visits. The precise 0.1″ searches return 295 records at AT 2026anyj, 1,466 at AT 2026aobq and 87 at the F129 candidate. Some are skycells, darks or other modes. The measurement selection requires a detector image or source catalog and verifies the sky position. The 41 F129 catalog hashes match v24. Program 1097 adds 42 earlier catalogs, including one F106 point.

The [Roman search](https://mast.stsci.edu/search/roman/) and [CAOM](https://mast.stsci.edu/portal/Mashup/Clients/Mast/Portal.html) are different clocks. Exact-ID Roman CAOM lookups returned 518 matches among the requested programs. The release column is the observation-level t_obs_release timestamp when available. A blank means that time could not be verified. Example r0108903032001001001_0001_wfi02_f158 began 2026-11-05T15:03:25.131 UTC, has a CAOM release field of 2026-11-05T17:49:57.990 and an ASDF creation time of 2026-12-05T11:05:01. These files were accessible in December. The CAOM timestamp does not establish when that particular version first became publicly downloadable. Archive opening and [Prompt product changes](https://roman-docs.stsci.edu/roman-news-hub/roman-data-access-faq) complicate that inference. The December 15 AT 2026anyj images and December 7 AT 2026aobq images lack verified release timestamps in this query. The December 18 TNS reports are distinct from acquisition and processing.

Webb CAOM searches for level-3 imaging and spectra cover MJD 61379–61394, December 5 through the end of December 19 UTC. They returned 103 image rows and 745 spectral rows. Forty-five image IDs were inventoried in v24. These are query rows, including scheduled release fields later on December 19. Only retrieved products establish access. The 58 new Skyfire spectral products, including background entries, were observed December 17, 2025, processed October 10, 2026 and released December 18 at 13:34:32.993 UTC. The Pegasus W mosaics span November 23–December 15, 2025, were processed October 12, 2026 and released December 16 at 09:17:35.995 UTC. Webb spectra of SN 2026ahvu were acquired and released December 8, 2026. J0146+4914, SN 2026obc and CAPERS spectral products are comparison or screening records without new classifications.

[products.csv](products.csv) lists **204 product records** representing 193 observation IDs, 163 records beyond v24. There are 51 Roman detector images, 83 catalogs, 66 Webb spectra, two NIRCam catalogs and two NIRCam image strips. Each catalog and full detector image or spectrum has a SHA-256. For the two oversized Pegasus W images only the requested SCI row bytes are hashed in sha256. headerSHA covers the first 57,600 bytes separately. startByte is inclusive, stopByte exclusive. Coordinates are ICRS degrees at the extraction or spectral position. Blank coordinates denote missing individual slit positions. Times are UTC, exposures in seconds, photometry in nJy, spectra in µJy and integrated lines in erg s⁻¹ cm⁻². Retrieval and presentation are December 19, 2026.

## Measurements and controls

**Roman imaging.** [cut25.py](cut25.py) uses the detector GWCS inverse at the exact position and a spline-sampled north-up tangent grid with east left, 0.11″ step and 641² samples. The saved central stamps span 81² samples. Project finite data and error values with bits 0 and 1 clear. Multiply DN/s by the [per-image calibration](https://roman-pipeline.readthedocs.io/en/stable/roman/photom/description.html). Check relative registration with reciprocal matches of filtered peaks beyond the target. F158 middle/late stacks have 90th-percentile matched separations at most 0.11″, at the resolution of the grid. Use medians at common pixels. A shared Gaussian smoothing test probes sensitivity to resolution. Full PSF matching and persistence modeling were not performed.

[measure25.py](measure25.py) sums 10×10 fractional subpixels in each aperture, subtracts the 0.55–0.88″ local median and multiplies by pixel solid angle. A shifted 0.67–1.01″ sky annulus, 0.30″ aperture, and Gaussian σ 1.05 grid pixels give separate sensitivity trials. The field controls are valid apertures on an offset grid with 14-pixel pitch and radii 15–85 pixels. For AT 2026aobq an extra comparison ring samples 50.25 pixels from the bright star at column/row offsets −37, −34. These are structured backgrounds. Scatter is 1.4826 × MAD, not a Gaussian false-alarm probability. Native detector trials also mask all nonzero DQ and retain the 31² data, error and DQ arrays in [stamps.npz](stamps.npz). Native units there are DN/s, with the conversion, pixel area and floating center in [evidence25](evidence25). Discarding flagged pixels can itself bias sums. A single extra WFI08 0001 calibrated request returned HTTP 403. The associated catalog was usable. Its image was omitted and other frames supplied the check.

**Repeat search.** [pulse25.py](pulse25.py) reuses the verified v24 F129 catalog cut, reciprocal 0.09″ matches and disjoint reference groups. Six exposures may span no adjacent start gap above six minutes. Require five usable points. Depth is one minus the ratio of in-window to out-of-window medians. Every control gets its own largest depth across eligible windows. F129 uses 627 other S/N ≥150 controls valid in the original window. The alternate-band comparisons restrict S/N to within 25% of the candidate after requiring reference S/N above 120, neighbor distance over 1.5 catalog units and over 85% usable epochs. These ensembles include the comparison stars in their own median normalizations. The position match and clean detector apertures provide different checks. [windows.npz](windows.npz) contains F129 control labels, median S/N and 25×627 scan depths.

**Webb.** [strips25.py](strips25.py) requests FITS headers and only the central SCI strips. [peg25.py](peg25.py) matches independently extracted catalog centroids and compares concentric areas. F115W minus F277W uses catalog total AB magnitudes. Expected foreground is annulus count divided by three and uncertainty is the square root of inner count plus outer count divided by nine. Display-only row medians are removed before smoothing and sampling at 0.12″. [sky25.py](sky25.py) rejects unusable flags and nonpositive errors, integrates in frequency with a local median in sidebands 0.010–0.023 µm from the center and varies the 0.0055 µm half-width to 0.0045 and 0.007 µm. Predictions use approximate vacuum wavelengths [O III] 0.500824 and 0.4960295, Hβ 0.486268 and Hα 0.656461 µm. [Atomic data reference](https://physics.nist.gov/asd). Centroid trials use 400 Gaussian draws with a shared background draw and fixed seed. Formal line errors exclude covariance and instrumental calibration. Windows shifted ±0.014 µm are negative checks. Distances use Astropy Planck18. [spectra.npz](spectra.npz) stores wavelength, flux density and error for the selected systems and control spectra.

## Exact rebuild

From a complete repository checkout, work in new directories. Point `base` at the pinned Sky-research-v24.zip and `sky` at the original Sky-data.zip. Both are kept outside Git. The earlier [v23 release](https://github.com/asouth2008/Parallax-Space-Research/releases/tag/parallax-v23-data) carries identical Sky-data.zip bytes. Inputs are pinned by file hashes, independent of the eventual v24 commit ID.

```bash
set -e
python parallax/tools/build25.py build-v25 --baseline "$base"
python parallax/tools/pack25.py "$base" build-v25/Parallax-v25.html build-v25/sky.sqlite build-v25/Sky-research-v25.zip
python research-data/v25/verify25.py build-v25/Sky-research-v25.zip build-v25/Parallax-v25.html "$sky" build-v25/sky.sqlite
python research-data/v25/verify25.py parallax/Parallax-v25.html build-v25/Parallax-v25.html
python parallax/v25/smoke25.py build-v25/Parallax-v25.html "$sky"
```

Without --baseline, build25.py uses the versioned working tree. The ZIP also rebuilds its viewer via `cd cosmos && python make.py`, writing ../Parallax.html. Python 3.12.16, SQLite 3.55.0, zlib 1.4 and Playwright 1.62 were used. PARALLAX_CHROME can specify the headless browser. The packer uses ZIP method 14 for larger members including a lossless recompression of the older CO FITS file. Compare the prior decoded SHA-256, not the compressed stream. Preserve pinned release bytes if local compression or SQLite differs. For exact publication from the overlay, pass the patched viewer and database to pack25.py. [Release hashes](RELEASE.json) include the unchanged data ZIP.

### Repeat the science

In an empty working directory set `repo` to the absolute checkout. Live archive searches can change, so compare IDs and hashes before interpreting differences. This optional reanalysis uses over 11 GB of transfers, with detector files processed sequentially in small concurrent groups. The small offline build needs no mission downloads. Use Astropy 7.2.0, NumPy 2.3.5, SciPy 1.17.0, PyArrow 26.0.1, asdf 6.0.0, roman_datamodels 1.2.0, gwcs 1.0.4 and Pillow 13.0.0.

```bash
set -e
d="$repo/research-data/v25"
old="$repo/research-data/v24"
bash "$d/fetch25.sh"
python "$d/measure25.py"
python "$d/sky25.py"
python "$d/peg25.py"
mkdir oldcats
awk '/r01098.*_cat.parquet$/ {print $2}' "$old/PRODUCTS.sha256" | while read -r f; do
  curl -fsSL "https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/$f" -o "oldcats/$f"
done
python "$d/pulse25.py" oldcats
python "$d/assemble25.py" "$old/evidence24" "$old/inventory24"
cmp out/products.csv "$d/products.csv"
cmp out/evidence25 "$d/evidence25"
```

The survey arrays in inventory25 follow SQLite tables sites25, recent25 and webb25. The database joins are roman25 and spectrum25. In the ZIP new source and supporting data are under v25, previews under cosmos/figures25 and the numerical record under cosmos/assets/evidence25. [charts25.py](charts25.py) builds the two SVG figures and photometry.csv from the repository evidence file. The original v24 manifest is retained under v24-previous.

## Credit and reuse

Parallax by Aaron South. Project code remains under Apache 2.0. [Source policy](../SOURCES.md) · [MAST mission acknowledgements](https://archive.stsci.edu/publishing/mission-acknowledgements) · [Data attribution](https://archive.stsci.edu/publishing/data-attributions). This analysis uses observations from the Nancy Grace Roman Space Telescope and NASA/ESA/CSA James Webb Space Telescope obtained through MAST at the Space Telescope Science Institute. Credit NASA, STScI and Caltech/IPAC for Roman WFI and NASA, ESA, CSA, STScI and the observing teams for Webb. Honor the source-specific terms, prior notices and third-party licenses. New previews, extracts, tables and measurements are derived evidence. Complete mission originals are retrieved directly from the providers.
