from wider import *
import time
for name in 'NGC3198 NGC2841 NGC3109 NGC2403 NGC7331 NGC7814 NGC0891 NGC5907 NGC5055 NGC6503 NGC3521 NGC7793'.split():
 r=d[d.Name==name].iloc[0];k='gal-'+name+'.jpg'
 if not (p/k).exists():
  time.sleep(9)
  fetch((k,'https://www.legacysurvey.org/viewer/jpeg-cutout?ra=%.5f&dec=%.5f&layer=ls-dr10&pixscale=%.3f&size=544'%(r.ra,r.dec,np.clip(r.Rdisk*13*206.265/r.Dist/544,.28,5))))
