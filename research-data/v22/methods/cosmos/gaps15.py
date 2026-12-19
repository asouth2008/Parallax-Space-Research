from img15 import *
g=[]
for path in V.glob('jw09320-o009*i2d.fits'):
 with fits.open(path) as f:
  a=grid(f);g.append(dict(**meta(path),valid=float(np.isfinite(a).mean()),target=bool(np.isfinite(a[400,400]))))
save('n300_gaps',pd.DataFrame(g))
