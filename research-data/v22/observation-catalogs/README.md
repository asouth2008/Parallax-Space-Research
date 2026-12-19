# Unpacked Roman observation catalogs

This is an in-progress upload of the v22 Roman detection files from MAST. It is not the complete observation set yet. See [the archive inventory](../Sky-data-inventory.tsv) for the expected catalog entries. Roman WFI data: NASA, STScI, and Caltech/IPAC, via MAST. See [source rules](../../SOURCES.md).

Sky atlas  /  Roman observation store
Load the intact ZIP in the atlas Observations panel. Each .bin entry contains one catalog, in the order of manifest.csv. Column-major little-endian arrays, each with N elements and no padding. First two fields float64 in degrees. Label and three flag columns int32. Other fields float32, fluxes in nJy, angular fields in arcseconds. No filters applied. Archive hashes refer to original source files. Use filename plus label as the detection key. The reader example runs after unpacking.
ra dec label psf_flux psf_flux_err aper02_flux aper04_flux nn_distance warning_flags image_flags psf_flags kron_flux kron_flux_err fwhm