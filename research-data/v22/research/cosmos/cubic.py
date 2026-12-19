# Refit with a bicubic interpolator confined to a small padded patch of each FITS map.
from pathlib import Path
s=Path('roots.py').read_text().split('   cand=[]')[0]
code=Path('refine39.py').read_text().split("exec(src+'''")[1].split("''')")[0]
s=s.replace("for method in (['all','pair'] if fam==39 else ['all']):","if fam!=39: continue\n  for method in ['pair']:").replace("   B=P", "   B=P")
s=s.replace("  B=P-f*de(P)", """  from scipy.interpolate import RectBivariateSpline
  ix,iy=np.floor(P.min(0)/pixscale+center-4/pixscale).astype(int)
  jx,jy=np.ceil(P.max(0)/pixscale+center+4/pixscale).astype(int)
  def interp(a):
   return RectBivariateSpline((np.arange(iy,jy)-center[1])*pixscale,(np.arange(ix,jx)-center[0])*pixscale,a[iy:jy,ix:jx],kx=3,ky=3)
  tables={id(v):interp(v) for v in (data+([psi] if team!='cats' else []))}
  def bilinear(a,q):return tables[id(a)].ev(q[...,1],q[...,0])
  B=P-f*de(P)""")
exec(s+code.replace('refit39.csv','refit39_cubic.csv'))
