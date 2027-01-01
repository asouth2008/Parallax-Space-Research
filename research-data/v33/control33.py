"""Reanalysis, no blind validation claims. PSF and blocked-control stress tests."""
from fields31 import *
from velocity32 import cube,sample
from scipy.ndimage import shift,laplace
def arc():
 d=json.load(open(O/'dragon.json'));peaks=d['rows'];rows=[]
 for i,b in enumerate(['200','115']):
  r=d['visits'][i];sel=d['results'][2*i]
  n=365;ra=39.97535416666667-15/3600/np.cos(np.deg2rad(-1.57826667));dec=-1.57826666666665-24/3600
  u,v=[sw('jw0'+k+'*f'+b,ra,dec,.04,n)[0]for k in ['9371','7345']]
  a=shift(u,(-r['dy']/.04,-r['dx']/.04),order=1,cval=np.nan)
  h=lambda t:smooth(t,.15/.0942)-smooth(t,.48/.0942)
  a=h(a);v=h(v);dy,dx=np.gradient(a);yy,yx=np.gradient(dy);xx=np.gradient(dx,axis=1)
  diff=v-sel['scale']*a
  X=np.stack([np.ones_like(a),a,dx,dy,xx,yy,yx],2)
  Y,W=np.mgrid[-n:n+1,-n:n+1]*.04;Y+=24;W+=15
  fit=[]
  for r in peaks:
   rad=np.hypot(W-r['x'],Y-r['y'])
   mask=(rad>.30)&(rad<1.8)&np.isfinite(a+v+yy+xx)
   co=np.linalg.lstsq(X[mask],diff[mask],rcond=1.e-6)[0]
   rem=diff-X@co
   # Equal-area mean contrasts and nonoverlapping displaced comparisons at 0.6 and 1.2 arcsec.
   def aperture(x,y):
    w=np.hypot(W-x,Y-y);return np.mean(rem[w<.105])-np.mean(rem[(w>.19)&(w<.25)])
   x,y=r['x'],r['y'];flux=aperture(x,y)
   ctrl=[aperture(x+q*np.sin(t),y+q*np.cos(t))for q in [.6,1.2]for t in np.arange(8)*np.pi/4]
   rank=1+sum(abs(v)>=abs(flux) for v in ctrl)
   center=np.unravel_index(np.argmin(rad),rad.shape)
   rows.append(dict(band=b,idx=r['rank'],original=diff[center],corrected=rem[center],contrast=flux,control=mad(np.array(ctrl)),rank=rank,scale=co[1]+sel['scale'],shiftx=40*co[2],shifty=40*co[3]))
   if r['rank']==1:print(rows[-1])
   if r['rank']<=3 and b=='200':
    iy,ix=center;s=np.s_[iy-41:iy+42,ix-41:ix+42]
    for j in [a,v,diff,rem]:fit.append(j[s])
  if b=='200':grid({str(i):t for i,t in enumerate(fit)},'zoom.jpg',166,4)
 print('rank1 either',[(k['band'],k['idx'])for k in rows if k['rank']==1])
 table('knots.csv',rows)
def lane():
 V,w=cube();rows=[];fits=[]
 for k in ['m','n']:
  t=np.genfromtxt(B/('v31/'+k+'line.csv'),delimiter=',',names=True)
  e,n=t['east'],t['north']
  x,y=w.world_to_pixel_values(202.469+e/(3600*np.cos(np.deg2rad(47.195))),47.195+n/3600)
  native=V[:,np.rint(y).astype(int),np.rint(x).astype(int)].T
  matched=sample(V,w,e,n,1.5)
  # Fixed integration windows centered at the existing CO peak. Reused CO, deliberately conditional.
  peak=np.array([float(r['peak'])for r in csv.DictReader(open(B/'v32/gas32.csv')) if r['field']==k and int(r['idx'])<len(e)])
  assert len(peak)==len(e)
  vel=np.arange(-297.5,300.,5)
  def integrated(a,u):
   d=abs(vel-peak[:,None])<=u
   return 5*np.sum(d*(a-np.median(a[:,abs(vel)>195],1)[:,None]),1)
  grids=[integrated(native,30),integrated(matched,30),integrated(matched,60)]
  rho=lambda a,b:float(spearmanr(a,b).statistic)
  ok=(t['p']>=.8)&(t['jet']==0)&(np.hypot(e-1.409,n-.929)>6)&(np.hypot(e+4.8,n-22.8)>4.8)
  for name,s in zip(['native30','beam30','beam60','thermal'],grids+[t['heat']]):
   for growth in [0,1]:
    m=ok&np.isfinite(s)&(t['p']>=([.8,.99][growth]))&(t['radius']>=[4,8][growth])
    # All v31 rows are grid samples. The extra v32 marker is already omitted.
    # Correlation and leave-one-block-out sensitivity. No new fit on held-out CO.
    groups=np.unique(t['block'][m])
    for weight in [.25,.5]:
     p=(t['f187']-weight*t['f150']-(1-weight)*t['f200'])/(1-(1-weight)*.05)
     vals=[rho(p[q],s[q])for g in groups for q in [m&(t['block']!=g)]]
     fits.append(dict(field=k,name=name,growth=growth,weight=weight,n=m.sum(),blocks=len(groups),rho=rho(p[m],s[m]),low=min(vals),high=max(vals)))
  print(k,len(t),[(a['name'],a['n'],round(a['rho'],3))for a in fits if a['field']==k and a['weight']==.25])
  for j in range(len(e)):rows.append(dict(field=k,idx=j,native=round(grids[0][j],3),matched=round(grids[1][j],3),wide=round(grids[2][j],3)))
 table('stress.csv',fits);table('windows.csv',rows)
if __name__=='__main__':arc();lane()
