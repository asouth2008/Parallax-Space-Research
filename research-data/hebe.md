# Hebe: check the wavelengths, then interpret the spectrum

NASA released a [Webb finder image](https://science.nasa.gov/asset/webb/hebe-and-gn-z11-in-goods-north-field-nircam-image/)
on December 18, 2026. The image combines Webb observations from 2023 and
2025; the release date is not a new observing epoch. Look just above GN-z11
in the inset for Hebe, seen roughly 440 million years after the Big Bang.

[Übler et al.](https://arxiv.org/abs/2603.20360) report a hydrogen-line redshift
of 10.5862 ± 0.0003. Applying the same redshift to the two rest wavelengths,
using observed wavelength = rest wavelength × (1 + redshift), gives:

| Line | Rest wavelength | Expected observed wavelength |
| --- | ---: | ---: |
| He II | 1640 Å | 1.90014 µm |
| Hγ | 4342 Å | 5.03073 µm |

These predictions agree with the approximate 1.90 and 5.03 µm positions in
[NASA's labeled spectrum](https://science.nasa.gov/asset/webb/identifying-massive-pristine-stars-in-hebe-nirspec-ifu-spectrum/).
The hydrogen check uses the redshift inferred from that same line; it is a
units and provenance check, not an independent confirmation. The calculation
does not re-fit the spectrum.

Hebe's emission is consistent with light from Population III stars, possibly
mixed with later stars. The reported limit on gas metallicity is less than 2%
of the solar value at 3σ; a limit is not evidence that the abundance is exactly
zero. Individual Population III stars were not resolved by this analysis.

Reproduce locally: `python3 research-data/hebe.py`. No network or data download.
