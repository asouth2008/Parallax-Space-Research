"""Recalculate v23 from original, local science products. See docs/V23.md."""
from pathlib import Path
import csv, json, hashlib
import numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates
from scipy.optimize import minimize_scalar, brentq
from scipy.interpolate import CubicSpline
from astropy.io import fits
from astropy.coordinates import SkyCoord, get_body_barycentric
from astropy.cosmology import Planck18
from astropy.time import Time
from astropy.wcs import WCS
from astropy.utils import iers
import erfa

iers.conf.auto_download = False
R = 180*3600/np.pi
NGC = [22.3495707, -73.5541959]  # Meena et al., ICRS
CAV = [22.3633154, -73.5618594]  # cluster center
FWHM = dict(F1000W=.33,F770W=.27, F1130W=.38, F1500W=.49, F2550W=.83,
            F1280W=.43, F1800W=.59)
AS = 'https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:JWST/product/'
def sha(p):
    with open(p, 'rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()

def stamp(h, sky, step, n):
    """Sample a tangent-plane grid, east left, north up, arcsec."""
    a, b = sky
    j, i = (np.indices((n,n))-(n-1)/2)*step
    x, y = WCS(h['SCI'].header).world_to_pixel_values(
        a-i/(3600*np.cos(np.radians(b))), b-j/3600)
    def sample(k, order):
        return map_coordinates(h[k].data, [y,x], order=order, cval=np.nan)
    img = sample('SCI',1)
    img[(sample('WHT',0)<=0)|~np.isfinite(sample('ERR',1))]=np.nan
    return img, np.hypot(i,j), np.arctan2(j,i)

def match(a, band, step, target):
    sig = np.sqrt(target**2-FWHM[band]**2)/(2.35482*step)
    weight = gaussian_filter(np.isfinite(a).astype(float),sig)
    out = gaussian_filter(np.nan_to_num(a),sig)/np.maximum(weight,1.e-12)
    out[weight<.995]=np.nan
    return out

def grid(a, size, binning):
    # Independent robust display limits. Only compact binned statistics.
    s=size*binning
    k=(len(a)-s)//2
    z=np.nanmedian(a[k:k+s,k:k+s].reshape(size,binning,size,binning),axis=(1,3))
    lo,hi=np.nanpercentile(z,[2,99.8])
    g=np.arcsinh(12*np.clip((z-lo)/(hi-lo),0,1))/np.arcsinh(12)
    return dict(lo=lo,hi=hi,n=size,levels=''.join('x' if not np.isfinite(v)
                else format(round(v*15),'x') for v in g.ravel()))

def ngc(h,band):
    out=[]
    step=.11
    a,r,t=stamp(h,NGC,step,321)
    b,rb,_=stamp(h,CAV,step,181)
    for blur in [1.,1.5]:
        z=match(a,band,step,blur)
        v=match(b,band,step,blur)
        for radius in (2.,3.,4.):
            center=np.nanmedian(z[r<=radius])
            sectors=[]
            for j in range(8):
                m=(r>=6)&(r<10)&(np.floor((t+np.pi)*4/np.pi)==j)
                sectors.append(np.nanmedian(z[m]))
            bg=np.median(sectors)
            out.append(dict(radius=radius,blur=blur,center=center,sky=bg,
                excess=center-bg,low=center-max(sectors),high=center-min(sectors),
                cavity=np.nanmedian(v[rb<=radius]),sectors=sectors,
                coverage=np.isfinite(z[r<=radius]).mean()))
    return dict(rows=out,map=grid(match(a,band,step,1.),75,4),step=.44)

def quasar(h,band,coord):
    a,r,t=stamp(h,coord,.11,481)
    out=[]
    for blur in (0.,.85,1.1):
        z=match(a,band,.11,blur) if blur else a
        dy,dx=(np.indices(a.shape)-240)*.11
        for radius in (1.2,1.8,2.5,3.5):
            def measure(rr):
                m=rr<=radius
                ann=(rr>=4.5)&(rr<7)
                assert np.isfinite(z[m]).all()
                return (z[m]-np.nanmedian(z[ann])).sum()*1e9*(.11/R)**2
            blank=[measure(np.hypot(dx-16*np.cos(q),dy-16*np.sin(q)))
                   for q in np.arange(12)*np.pi/6]
            med=np.median(blank)
            out.append(dict(radius=radius,blur=blur,mJy=measure(r),blank=med,
                 scatter=1.4826*np.median(np.abs(np.array(blank)-med)),
                 controls=blank))
    return dict(rows=out,map=grid(match(a,band,.11,.85),75,2),step=.22)

def star(h,coord):
    t=h['SCI']
    x,y=WCS(t.header).world_to_pixel_values(*coord)
    j,i=np.indices(t.data.shape)
    m=(np.hypot(i-x,j-y)<3)&np.isfinite(t.data)
    weights=np.maximum(t.data[m]-np.nanmedian(t.data),0)
    u,v=[np.average(c[m],weights=weights) for c in (i,j)]
    scale=R*np.sqrt(t.header['PIXAR_SR'])
    dist=np.hypot(i-u,j-v)*scale
    ok=(h['WHT'].data>0)&np.isfinite(t.data)&np.isfinite(h['ERR'].data)
    bg=np.median(t.data[ok&(dist>1.3)&(dist<2)])
    # Bound the expensive aperture oversampling to the largest aperture.
    sel=ok & (dist<=1+scale)
    i,j=i[sel],j[sel]
    out=[]
    for radius in (.10,.14,.20,.28,.4,.7,1.):
        f=np.zeros(i.shape)
        for du in (np.arange(12)+.5)/12-.5:
            for dv in (np.arange(12)+.5)/12-.5:
                f+=np.hypot(i-u+du,j-v+dv)*scale<=radius
        f/=144
        area=f.sum()*scale**2/(np.pi*radius**2)
        flux=np.sum((t.data[sel]-bg)*f)*1e9*t.header['PIXAR_SR']
        out.append(dict(radius=radius,coverage=area,mJy=flux))
    a,_,_=stamp(h,coord,scale,77)
    return dict(rows=out,map=grid(a,75,1),step=scale,x=u,y=v,sky=bg,
                offset=np.hypot(x-u,y-v)*scale,scale=scale)

def images():
    meta={v['obs_id']:v for f in ('ngc','fresh') for v in json.load(open(f+'.json'))['data']}
    results={}
    for p in sorted(Path('raw').glob('jw*.fits')):
        if p.stem not in meta:continue
        cat=meta[p.stem]
        with fits.open(p) as h:
            pr=h[0].header
            assert h['SCI'].header['BUNIT']=='MJy/sr'
            band=pr['FILTER']
            sid=pr['PROGRAM']
            pos=[pr['TARG_RA'],pr['TARG_DEC']]
            if sid=='02662':
                item=ngc(h,band)
                pos=NGC
                key='n'+band
            elif sid=='06827':
                item=quasar(h,band,pos)
                key='q'+band
            elif sid=='12537':
                item=star(h,pos)
                key=band+p.stem.split('-')[-1]
            else:continue
            product=p.stem+'_i2d.fits'
            item.update(id=product,sha256=sha(p),url=AS+product,coord=pos,
                instrument=pr['INSTRUME'],band=band,proposal=sid,unit='MJy/sr',
                start=pr['DATE-BEG'],end=pr['DATE-END'],created=pr['DATE'],
                release=Time(cat['t_obs_release'],format='mjd').isot,
                seconds=cat['t_exptime'],pipeline=pr['CAL_VER'],crds=pr['CRDS_CTX'])
            results[key]=item
    return results

def perihelion():
    out={}
    for body in ('399','3'):
        raw=json.load(open('h'+body+'.json'))['result']
        assert 'DE441' in raw and 'GEOMETRIC' in raw
        tab=[line.split(',') for line in raw.split('$$SOE')[1].split('$$EOE')[0].strip().splitlines()]
        jd=np.array([float(v[0]) for v in tab])
        state=np.array([v[2:8] for v in tab],float)
        x=jd-jd[0]
        rate=np.sum(state[:,:3]*state[:,3:],axis=1)
        root=brentq(CubicSpline(x,rate),0.,7.)
        time=Time(jd[0],root,format='jd',scale='tdb')
        r=np.linalg.norm(state[:,:3],axis=1)
        dist=CubicSpline(x,r)(root)
        thin=brentq(CubicSpline(x[::6],rate[::6]),0.,7.)
        out[body]=dict(utc=time.utc.isot,tdb=time.tdb.isot,km=dist*149597870.7,
            decimation_s=(thin-root)*86400,days=root,
            track=np.round((r-dist)*149597870.7,2).tolist())
    def earth(t):
        v=erfa.epv00(jd[0],t)[0]
        return v['p']@v['v']
    epoch=brentq(earth,0.,7.)
    out['erfa']=dict(utc=Time(jd[0],epoch,format='jd',scale='tdb').utc.isot,
                      delta_s=(epoch-out['399']['days'])*86400)
    return out

def starfield():
    with open('gaia.csv') as f:
        cat=list(csv.DictReader(f))
    def numbers(k):
        return np.array([float(d[k] or '0') for d in cat])
    ids=[d['source_id'] for d in cat]
    p=ids.index('4472832130942575872')
    ra=np.radians(numbers('ra'))
    dec=np.radians(numbers('dec'))
    cd,sd=np.cos(dec),np.sin(dec)
    ca,sa=np.cos(ra),np.sin(ra)
    base=np.array([ca*cd,sa*cd,sd]).T
    east=np.array([-sa,ca,0*ca]).T
    north=np.array([-ca*sd,-sa*sd,cd]).T
    plx=np.maximum(numbers('parallax'),0)/1000
    rv=numbers('radial_velocity')
    vel=(east*numbers('pmra')[:,None]+north*numbers('pmdec')[:,None])/(1000*R)
    radial=base*(rv*plx/4.74047/R)[:,None]
    # Shortlist by tangent-plane closest approach. Refit including observer.
    proj=np.stack((east[p],north[p])).T
    x=base@proj
    dx=(vel-vel[p])@proj
    t=np.clip(-np.sum(x*dx,axis=1)/np.maximum(1.e-30,np.sum(dx*dx,axis=1)),11,22)
    gap=np.linalg.norm(x+dx*t[:,None],axis=1)*R
    keep=np.where((gap<4)&(np.arange(len(gap))!=p))[0]
    years=np.linspace(11,22,4019)
    def observer(y):
        return get_body_barycentric('earth',Time(2016+y,format='jyear',scale='tcb')).xyz.value.T
    obs=observer(years)
    rows=[]
    for j in keep:
        def vector(y,earth,perspective=True):
            def one(i):
                pos=base[i]+np.asarray(y)[...,None]*(vel[i]+radial[i]*perspective)-earth*plx[i]/R
                return pos/np.linalg.norm(pos,axis=-1,keepdims=True)
            return (one(j)-one(p))@proj*R
        seps=np.linalg.norm(vector(years,obs),axis=1)
        u=years[seps.argmin()]
        def solve(earth=True,perspective=True):
            def fun(y):
                return np.linalg.norm(vector(y,observer(y) if earth else 0,perspective))
            return minimize_scalar(fun,bounds=(max(11,u-.2),min(22,u+.2)),method='bounded',
                                   options={'xatol':1.e-9})
        res=solve()
        b=solve(False)
        flat=solve(True,False)
        start=res.x+np.arange(-70,71)/365.25
        path=vector(start,observer(start))
        year=Time(2016+res.x,format='jyear',scale='tcb')
        err=np.hypot(numbers('pmra_error')[[p,j]],numbers('pmdec_error')[[p,j]])
        unc=np.sqrt(np.sum((err*res.x)**2+numbers('parallax_error')[[p,j]]**2))
        rows.append(dict(id=ids[j],date=year.tt.isot,g=numbers('phot_g_mean_mag')[j],
            mas=res.fun*1000,bary_mas=b.fun*1000,baryDays=(b.x-res.x)*365.25,
            noRV_mas=flat.fun*1000,pmScale=unc,ruwe=numbers('ruwe')[j],
            observed=np.round(path,5).tolist(),bary=np.round(vector(start,0),5).tolist(),
            hasPM=bool(cat[j]['pmra']),source=cat[j]))
    return dict(count=len(cat),missing=sum(not c['pmra'] for c in cat),star=cat[p],
                rows=sorted(rows,key=lambda a:a['mas']))

def main():
    im=images()
    s=starfield()
    q=Planck18
    z=6.327
    sky=[]
    for name,pos,zone,pc,seconds,idx in [
        ('MZS-1',NGC,3,62000,62000*3.26156*31557600,88),
        ('J0100+2802',im['qF1280W']['coord'],6,q.comoving_distance(z).to_value('pc'),
         q.lookback_time(z).to_value('s'),89)]:
        gal=SkyCoord(*pos,unit='deg').galactic
        sky.append(dict(name=name,zone=zone,ra=pos[0],dec=pos[1],l=gal.l.deg,b=gal.b.deg,
                        pc=pc,seconds=seconds,idx=idx,source='field23'))
    data=dict(images=im,stellar=s,orbit=perihelion(),sky=sky,z=z,
              kpc_arcsec=q.kpc_proper_per_arcmin(z).value/60)
    Path('analysis23.json').write_text(json.dumps(data,allow_nan=False,default=float,
                                                  sort_keys=True,indent=2)+'\n')

if __name__=='__main__':
    main()
