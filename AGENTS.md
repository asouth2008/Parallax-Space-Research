# Parallax repository rules

- Read CONTRIBUTING.md and docs/SOURCES.md before changing observations,
  scientific claims, or asset attribution.
- Leave raw observations immutable. Record mission, program and product IDs,
  UTC observation time, release or retrieval date, detector/filter, calibration,
  source citation, and units when applicable. Reprocessed exposures are not new
  epochs. Keep observation, calculation, and interpretation separate.
- Preserve negative controls, uncertainty, and previous results. Label candidates
  and distinguish a non-detection or upper limit from an absence.
- Keep original observations and large generated artifacts out of Git. Prefer
  small local previews with clear credits and full details on demand. Do not embed
  an external tracker, credential, signed URL, or private file link in releases.
- Run the closest relevant checks before proposing a change; report what could
  not be reproduced. Do not publish a release or change licensing or repository
  settings without a maintainer decision.
