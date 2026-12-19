# Contributing

Open a focused pull request with the source, the calculation or display change,
and a check another person can reproduce. Keep unrelated changes separate.

**Observations.** Use a stable source URL or DOI, an observation or dataset ID
when available, a UTC epoch and separate release date, units and a coordinate
frame. Say what was measured, what was inferred, and what remains uncertain.
Provide control samples, uncertainties and alternative explanations for claims
about new signals.

**Media and data.** Link first. If you want to redistribute a file, record its
allowed terms, exact credit, required notices, and any modifications. Keep bulk assets and generated viewer builds separate from the source tree. Never add secrets or credentials to Git history.

**Check before review.** Run `python3 -m unittest discover -s parallax/tests -v`.
When changing the v22 viewer, also rebuild from the pinned input and check the
affected view at phone and desktop widths. Note which checks could not run.

**Maintainer workflow.** Propose changes on a branch; merge only after the
relevant tests pass. Do not force-push or delete the default branch.
