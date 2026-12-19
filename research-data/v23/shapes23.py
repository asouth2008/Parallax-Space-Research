"""Projected moments on the matched 1.5 arcsec grids. North through east."""
import json
import numpy as np
from astropy.io import fits
from measure23 import stamp,match,NGC
from pathlib import Path

def shapes(images):
    out=[]
    for k in ['nF1500W','nF2550W','qF1280W','qF1800W']:
        im=images[k]
        with fits.open('raw/'+im['id'].replace('_i2d','')) as h:
            a,r,t=stamp(h,im['coord'],.11,321)
            z=match(a,im['band'],.11,1.5)
        east,north=-r*np.cos(t),-r*np.sin(t)
        sectors=[np.nanmedian(z[(r>6)&(r<10)&(np.floor((t+np.pi)*4/np.pi)==j)]) for j in range(8)]
        for rad in [3.,4.,5.]:
            for bg in [min(sectors),np.median(sectors),max(sectors)]:
                w=np.where(r<=rad,np.maximum(0,z-bg),0)
                w/=w.sum()
                e,n=[np.sum(w*x) for x in (east,north)]
                xy=np.stack([east-e,north-n])
                cov=np.einsum('ijk,ljk,jk->il',xy,xy,w)
                val,vec=np.linalg.eigh(cov)
                out.append(dict(key=k,radius=rad,background=bg,east=e,north=n,
                    pa=np.degrees(np.arctan2(*vec[:,1]))%180,
                    ratio=np.sqrt(val[1]/val[0]),rmsMajor=np.sqrt(val[1])))
    return out

if __name__=='__main__':
    Path('shapes23.json').write_text(json.dumps(shapes(json.load(open('analysis23.json'))['images']),indent=2)+'\n')
