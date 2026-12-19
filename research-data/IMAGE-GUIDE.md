# A field guide to Parallax images

Use these examples to find the same feature in multiple observations. Coordinates below are in decimal degrees. Display colors and stretches help show structure; they are not direct flux measurements.

## Orion: same field, two telescopes

[Open the aligned Orion crop](v22/research/Orion-comparison.jpg). Start with the bright star near the middle of each panel. The narrow structures rising above and to its right are visible in both instruments. Parallax aligned the images using eight common stars. Different passbands and resolution mean this is not a measurement of motion.

*Webb source: [short-wavelength NIRCam Orion mosaic](https://esawebb.org/images/ann2301d/). NASA, ESA, CSA. Science leads and image processing: M. McCaughrean, S. Pearson. [ESA/Webb usage terms](https://esawebb.org/copyright/). Roman source: [Orion WFI mosaic, program 1083](https://www.stsci.edu/contents/media/images/01M8PTXZE1G93VD0VKC93WE705). NASA, STScI, Caltech/IPAC. Image processing: Joseph DePasquale (STScI), Robert L. Hurt (Caltech/IPAC), Alyssa Pagan (STScI), Dario Fadda (STScI), Maxime Rizzo (NASA-GSFC). Parallax crop and alignment; [archive methods](v22/research/log/Methods.md).*

## Abell 3128: one field, five filters

[Open the five-filter strip](v22/research/log/images/A.png). The panels are Roman F062, F106, F146, F158, and F213, in that order. The strip is centered at **RA 52.347729°, Dec −52.660470°**. The northern feature A-N is at **RA 52.347351°, Dec −52.660059°**, about **1.70 arcseconds** from the center.

The similar separation of A-N and A-S is worth checking, but it does not confirm gravitational lensing. The cutouts use separate display stretches. Use the [centroids](v22/research/log/feature.csv), [pair geometry](v22/research/log/pair.csv), and [background-subtracted measurements](v22/research/log/contrast.csv) for the comparison.

*Roman WFI data: NASA, STScI, Caltech/IPAC, via MAST. Parallax cutouts and labels. [Parent field and program 1061](https://www.stsci.edu/contents/media/images/01M8PR7VW15VN734N59F9GHHET).*

## Large Magellanic Cloud: marking the same source over time

![Six selected Roman exposures with measurement apertures circled at the same target position in each row](v22/research/photometry/record/frames.png)

The cyan rings show where Parallax checks each source through six selected Roman F146 frames. The top row is **L20186** at **RA 80.458421°, Dec −69.621251°**. Compare the center of the ring with nearby stars, then [inspect the bright, faint, and difference views](v22/research/cosmos/records/L20186.png). The cutouts are a visual check, not the full light curve. The project's analysis still retains two trial periods for L20186.

*Roman WFI data: NASA, STScI, Caltech/IPAC, via MAST. Parallax cutouts and aperture overlays. [Time-series methods](v22/research/photometry/Methods.md) · [Difference-image code](v22/research/cosmos/difference.py).*

[Research data](README.md) · [Source credit and reuse](SOURCES.md) · [Back to Parallax](../README.md)
