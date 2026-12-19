# Parallax v28 · One sky, different times

**Aaron South · 19 December 2026** · [Figures](FIGURES.md) · [Rebuild latest](REBUILD.md) · [Input records](products.csv) · [Release checksums](RELEASE.json)

Open **Explore → Light paths**. Drag the Earth-centered map. Tap Jupiter, the Gaia star or the quasar to resolve a single apparent direction into three different distances. Choose **Model** on phones. Select **Orion → Minimum¹ → Rotate in 3D → 500** to see why a close alignment on a photograph need never become a physical encounter. Select **M31** to follow two incompatible futures from the same starting position.

The clock in each coordinate system has its own meaning. The overview slider limits photon travel time. Jupiter and Orion use reception dates. The Andromeda clock measures elapsed time from a model state. For the nearby star, the slider switches distance estimators. Every underlying photograph is fixed. Future positions, the planet disk and the colored Orion rings are overlays. There is no measured present-day position for the distant quasar or a measured three-dimensional orbit for a shock.

## A test of the original Orion idea

A common sky origin does not require common velocities. Gemini [Bally et al., Table 2](https://arxiv.org/pdf/1502.04711) gives the [Fe II] features 10, 11 and 12 speeds of 138, 179 and 111 km/s at 414 pc and position angles of 354°, 353° and 357°. Treat the published angular vectors as fixed and adopt 2013 as the coordinate epoch. On a local tangent plane the 11–12 separation should decrease from 2.718″ at the 2022 Webb visit to 2.599″ in February 2026. A translating pattern would maintain 2.718″. An illustrative 1,200-year homologous expansion predicts 2.725″. Changes of −0.119″, zero and +0.008″ are the useful discriminants. The separation at either epoch alone depends on how the old knots are identified.

**A near miss is possible.** Under constant angular velocities the projected 11–12 minimum falls near 2100 at 0.239″ or 99 AU. Give 12 a 500 AU line-of-sight offset and the corresponding spatial separation becomes 510 AU. Proper motions constrain neither this gap nor relative radial drift. A 2007 position epoch advances the nominal minimum to 2094. PA rounding alone (independent uniform ±0.5°) spans 0.161–0.315″ in the middle 90% of trials. Perturbing PA by ±5°, speed by ±10% and each coordinate by ±0.05″ instead gives 0.036–1.017″ and years 2079–2132. These are stress ranges from 10,000 seeded draws, without claimed probability coverage. Pairs 10/11 and 10/12 have nominal projected minima of 0.898″ and 1.162″ at different times. A simultaneous three-way encounter is poorly motivated.

**The public images fail the motion check.** Webb F162M resolves compact structures against stellar diffraction. F182M and the H₂-sensitive bands trace different rims. With strict Roman masks, one F158 detector has insufficient common pixels in all three 1.15″ apertures. The other gives 14 compact alignment controls with offsets dispersed by 0.077″ east and 0.192″ north. The correlations for knot 11 favor shared over individual motion (0.337 vs 0.294) while 12 favors the opposite (0.395 vs 0.473). These overlapping patches are dependent. Neither instrument/filter pairing isolates the same line emission. A tie scatter is a diagnostic, not an error on the relative separation. There is no secure new motion measurement.

For distance context, 131 Gaia DR3 stars within 0.044° pass RUWE <1.4 and parallax S/N ≥10. The median Bailer-Jones geometric distance is 394.57 pc, central 68% of the selected stars 375–409 pc. Thirty IDs recur in the earlier Orion astrometry table and their median is 393.76 pc. Dust and brightness affect inclusion. No star is assigned to a knot. At 395 pc the same angular minimum is 94 AU. Altering distance changes the implied transverse speed and separation together, leaving the angular time of closest approach invariant.

**Next decisive check.** MAST listed GO 7782 F150W2/F162M mosaics 002 and 004 at this position, observed 27 February and 4 March 2026. Both were EXCLUSIVE_ACCESS on the cutoff date. The listed release times are 2 March 2027 17:04:26.990 and 4 March 2027 20:19:25.993 UTC. No exclusive pixels were used. Verify local weight, masks and common morphology on release, fit a local stellar transform with held-out checks, match PSFs, fit the same compact ridges blind to the forecast and test both visits. A relative error below about 0.04″ is desirable to discriminate a 0.119″ change. Five days between those visits is a replication check. Neither visit is a new four-year baseline relative to the other.

[Registered samples](knots.npz) · [Position tests](registration.csv) · [Sky predictions](epochs.csv) · [Approaches](closest.csv) · [Gaia controls](anchors.csv) · [Calculation](knots28.py)

## A moving foreground and a disputed background

Gaia-CRF3 explicitly links source 3799827901155912832 to SDSS J114356.35+025954.7. Its parallax is 0.125 ± 0.331 mas. The stellar distance estimate for that row is inappropriate. The Gaia QSOC redshift of 1.86178 (flag 27) disagrees with the adopted Sloan 3.417. This matters for the emission clock. It has virtually no bearing on the planet's occultation geometry.

Reusing 4,303 unmasked positive-weight pixels in [SDSS plate 4766, MJD 55677, fiber 170](https://skyserver.sdss.org/dr17/VisualTools/quickobj?plate=4766&mjd=55677&fiber=170), the median blue-to-red flux ratio at 377–398 vs 418–439 nm is **0.0012** (block bootstrap 16–84% −0.0085 to 0.0874). The 567–588 vs 592–613 nm control is 1.021 (0.979–1.058). Shifting the break windows gives 0.0085. This favors the 402.72 nm high-z Lyman edge over a 260.93 nm edge outside the spectrum. The Lyα window near 536.96 nm is enhanced. The lower-z Mg II window near 800.73 nm shows no corresponding excess. An intervening absorber and broad blended lines complicate interpretation. This tests two assignments without refitting a unique redshift. The DR12/16/17 reductions share the 2011 April 26 spectrum. [Planck18](https://docs.astropy.org/en/stable/api/astropy.cosmology.realizations.Planck18.html) gives 11.937 vs 10.276 Gyr lookback, 6.882 vs 5.098 Gpc comoving and 1.558 vs 1.782 Gpc angular-diameter distance.

**Geometric prediction for 7 December 2027.** ICRS 175.98481496°, +2.99852954° is 0.078″ from the earlier Sloan aim. [JPL Horizons](https://ssd.jpl.nasa.gov/horizons/) target 599, JUP365 merged, one-minute astrometric ICRF directions, down-leg light time included. With an oblate 71,492 × 66,854 km Jupiter, the geocentric interval is about **04:35:45–06:48:06 UTC**, minimum center separation 3.415″ at 05:41:44. Jupiter is 5.513 AU away, about 45.85 light minutes. The equatorial circle starts 20.7 s earlier, the old aim 4.9 s earlier, and adding 300 km to the limb 17.5 s earlier. A +0.1″ east shift delays entry by 23.0 s. These are sensitivities. The displayed seconds are for reproducing the calculation.

| Site | Ingress UTC | Egress UTC | Altitude at entry / exit |
|---|---|---|---|
| La Palma | 04:31:12 | 06:45:15 | 35.3° / 59.4° |
| Greenwich | 04:33:10 | 06:45:28 | 34.4° / 41.4° |
| Denver | 04:32:03 | 06:42:02 | −32.4° / −9.6° |

Gaia 3799828008530775040, at 1,642 pc (1,584–1,710), lies about 29″ north. Propagating its proper motion from 2016 gives a geocentric minimum 30.19″, safely outside the disk. Legacy DR10 and PS1 independently show both sources. PS1 r residuals (east, north) are (+0.085,+0.176)″ for the quasar and (+0.119,+0.146)″ for the star at 2.3″ aperture. Shared offsets, stack epochs, proper motion and bright-star saturation limit a subarcsecond comparison. Do not replace Gaia positions with these centroids. Recheck the observer site and updated ephemeris near event time. Atmospheric transparency, bending, glare, daylight, local horizon and signal-to-noise can preclude an optical detection.

[Line tests](lines.csv) · [Optical centroids](optical.csv) · [Contacts](contacts.csv) · [Projection and spectrum](limb28.py)

## Bound does not imply a central passage

The archived Gaia analyses give different transverse speeds. At 761 kpc in the disk frame, the full and supergiant samples imply 181.47 and 13.79 km/s. In a five-trillion-solar-mass two-body trial both are bound. The full sample turns at **511.54 kpc after 3.314 Gyr**. The supergiant solution reaches 300 kpc after **2.480 Gyr**. Extending point masses to kiloparsec distances gives a formal 2.59 kpc minimum in the second case, far outside the approximation's useful regime.

In the full-sample uncertainty experiment at that mass, 62.77% of 30,000 draws are bound and only 0.327% enter 300 kpc. That radius is a common diagnostic. It is not a measured halo edge. Full-sample 16–84% minima span 465–651 kpc. Supergiant draws all enter the test radius. Moving to the halo frame shifts the supergiant median minimum from 3.68 to 20.19 kpc. These draw fractions describe the assumed errors, not merger probabilities.

The test extends the earlier 2.5 Gyr calculation to the first turning point. For relative specific energy E and angular momentum h, the Kepler minimum is h²/[GM(1+√(1+2Eh²/(GM)²))]. Direct DOP853 integration agrees to better than 0.00001 kpc in all 24 runs. The four archived mass-threshold distributions are reproduced before evaluating the new metric. The reference state inherits the earlier observer correction. Roughly 2.48 Myr of photon travel separates the observed Andromeda from a simultaneous local state. No precision retarded-state reconstruction, dynamical friction, extended halos, M33, Magellanic perturbation or cosmological expansion is included. Independent proper-motion tracers and satellite residuals can discriminate the velocity estimates. [Earlier inputs](https://github.com/asouth2008/Parallax-Space-Research/blob/parallax-v27-data/research-data/v22/research/cosmos/group20.py) · [M31 study](https://arxiv.org/abs/2612.10982) · [Merger context](https://arxiv.org/abs/2408.00064) · [Trials](gravity.csv) · [Sensitivity](sensitivity.csv) · [Calculation](gravity28.py)

## A shared sky

The v27 map had 10,856 time entries and separate calculation tables. The new path view keeps them intact. The shared key is source plus index. The same quasar, Jupiter and Andromeda now lead into their alternative states. The three Orion positions carry a trial 414 pc scale. The Gaia control carries its catalog distance. The overview samples the existing depth18 catalog and the active directions, and the full light-horizons index retains later records. Coordinates from different reference epochs should never be treated as a simultaneous survey.

J0146+4914 and ATO J026.6489+49.2452 are two study names for one GO 9294 target. The same 1.2″ aperture subtends 68.013 or 67.903 AU at 56.678 or 56.586 pc. The 7.7 and 18 µm matched-width aperture measurements are 75.651 and 152.429 µJy from the same 2025 visit. Switching distance cannot turn sequential filters into a simultaneous spectrum. A future interleaved sequence would help.

```sql
SELECT * FROM paths28 WHERE entity IS NOT NULL;
SELECT * FROM relation28 WHERE origin IN ('jup','k11','m31');
SELECT * FROM field_depth28 WHERE legacy=1;
SELECT * FROM encounter28 WHERE mass=5 AND distance=761;
SELECT * FROM images28 WHERE type='Webb SCI strip';
```

This round adds testable alternatives and an audit route. No new object, collision, independent transient epoch or production rate is claimed. [Credits and data policy](../SOURCES.md) · [Observations and image transforms](FIGURES.md) · [Offline recalculation](audit28.py)
