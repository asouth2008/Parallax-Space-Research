from wider import *
import time
for name in 'NGC2915 NGC3741 D631-7 UGC07399 NGC2366 NGC2683 NGC4013 NGC4051 NGC4217 NGC5005 NGC6015 NGC4214'.split():
 r=d[d.Name==name].iloc[0];k='gal-'+name+'.jpg'
 if not (p/k).exists():
  time.sleep(9)
  fetch((k,'https://www.legacysurvey.org/viewer/jpeg-cutout?ra=%.5f&dec=%.5f&layer=ls-dr10&pixscale=%.3f&size=544'%(r.ra,r.dec,np.clip(r.Rdisk*13*206.265/r.Dist/544,.28,5))))
