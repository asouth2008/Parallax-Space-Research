"""Independent propagation route and uncertainty/sensitivity checks."""
from astropy.time import Time
from astropy.coordinates import SkyCoord,get_sun,get_body_barycentric
from astropy import units as u
import numpy as np

def crosscheck(s):
    r=s['rows'][0]
    ts=Time(r['date'],scale='tt')
    # Use ERFA starpm via Astropy for a second prediction at the fitted time.
    xyz=[]
    rng=np.random.default_rng(20261219)
    for b in [s['star'],r['source']]:
        def draw(k):
            a=float(b[k])
            return np.r_[a,rng.normal(a,float(b[k+'_error']),4096)]
        x=SkyCoord(np.full(4097,float(b['ra']))*u.deg,
                   np.full(4097,float(b['dec']))*u.deg,
                   distance=1000/draw('parallax')*u.pc,
                   pm_ra_cosdec=draw('pmra')*u.mas/u.yr,
                   pm_dec=draw('pmdec')*u.mas/u.yr,
                   radial_velocity=draw('radial_velocity')*u.km/u.s,
                   obstime=Time(2016,format='jyear',scale='tcb'))
        pos=x.apply_space_motion(ts)
        xyz.append(SkyCoord(pos.cartesian.without_differentials()-get_body_barycentric('earth',ts)))
    angle=xyz[0].separation(xyz[1]).mas
    return dict(atMinimumMas=angle[0],marginal16_84=np.percentile(angle[1:],[16,84]).tolist())

def compare(roman):
    bins=roman['bins']
    rates={}
    for field in ('psf_flux','aper02_flux','aper04_flux'):
        rates[field]={}
        for k in ('near','isolated'):
            weights=np.array([r['isolated'] for r in bins],float)
            weights/=weights.sum()
            n=np.array([r[k] for r in bins])
            p=np.array([r[k+field] for r in bins])/n
            rates[field][k]=[float(weights@p),float(np.sqrt((weights**2)@(p*(1-p)/n)))]
    return rates
