# Contributing

Open a focused pull request with the source, the calculation or display change,
and a check another person can reproduce. Keep unrelated changes separate.

**Observations.** Use a stable source URL or DOI, an observation or dataset ID
when available, a UTC epoch and separate release date, units and a coordinate
frame. Say what was measured, what was inferred, and what remains uncertain.
Provide control samples, uncertainties and alternative explanations for claims
about new signals.

**Media and data.** Link first. If you want to redistribute a file, record its
allowed terms, exact credit, required notices, and any modifications. Do not add
bulk assets, generated viewer builds, secrets, or credentials to Git history.

**Check before review.** When the source is available, run its unit tests.
When changing the v22 viewer, also rebuild from the pinned input and check the
affected view at phone and desktop widths. Note which checks could not run.

**Maintainer workflow.** Propose changes on a branch; merge only after the
relevant tests pass. Do not force-push or delete the default branch.
