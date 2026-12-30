"""Cross-identify v31 apertures. HST catalog fits and new JWST tests are distinct."""
from fields31 import *
from returns31 import ap
from astropy.cosmology import FlatLambdaCDM
ra=34.3997;de=-5.195;cos=np.cos(np.deg2rad(de))
xy=lambda x,y: np.array([(ra-x)*cos*3600,(de-y)*3600])
def run():
 a=fits.getdata(next(R.glob('3d/*/*zfit.linematched.fits')));l=fits.getdata(next(R.glob('3d/*/*linefit.linematched.fits')))
 g=[q.split('\t')for q in open(R/'grism.tsv')if q[0].isdigit()]
 pts=np.array([xy(float(q[1]),float(q[2]))for q in g]);tree=cKDTree(pts)
 inp=list(csv.DictReader(open(B/'v31/knots.csv')))[:4];positions=np.array([xy(float(q['ra']),float(q['dec']))for q in inp])
 z={};masks={};regs=[]
 for p in sorted(R.glob('jw0[17]*.meta')):
  b=p.stem[-4:]
  if not p.name.startswith(('jw01837','jw07814')):continue
  r=sw(p,n=122)[0];z.setdefault(b,[]).append(r-np.nanmedian(r))
 for b in z:
  masks[b]=np.sum(np.isfinite(z[b]),0);z[b]=np.nanmedian(z[b],axis=0)
 for b in ['200w','140m','182m','300m','444w']:
  r=z[b];h=smooth(r,1)-smooth(r,6);ys,xs=np.where((h==maximum_filter(h,7))&(h>6*mad(h)))
  src=np.c_[xs-122,ys-122]*.08
  d,j=tree.query(src);ok=(d<.35)&(cKDTree(positions).query(src)[0]>1)
  offset=np.median(pts[j[ok]]-src[ok],0)
  ctrl=[int(sum(tree.query(src[ok]+offset+q)[0]<.18))for q in [[2,0],[0,2],[-2,0],[0,-2]]]
  row=dict(band=b,n=int(sum(ok)),offset=offset.tolist(),resid=np.median(np.linalg.norm(pts[j[ok]]-src[ok]-offset,axis=1)),control=ctrl)
  regs.append(row);print('grid',row)
 ref=np.array(regs[0]['offset'])
 near=tree.query(positions+ref,k=2)
 ctrl=[int(sum(tree.query(positions+ref+q)[0]<.18))for q in [[2,0],[0,2],[-2,0],[0,-2]]]
 dja=json.load(open(R/'dja44.json'))['data']
 rows=[];cosmos=[FlatLambdaCDM(H0=h,Om0=om)for h,om in [(70,.3),(67.4,.315)]]
 for v,pos,dist,idx in zip(inp,positions,*near):
  q=g[idx[0]];n=int(q[0]);f=a[a['phot_id']==n][0];e=l[l['number']==n][0]
  dj=min((np.linalg.norm(xy(r[2],r[3])-pos),r[1])for r in dja if r[2] and r[3])
  print(v['tag'],n,dist,dj)
  m=dict(tag=v['tag'],ra=float(v['ra']),dec=float(v['dec']),x=pos[0],y=pos[1],id=n,grism=q[3].strip(),gra=float(q[1]),gdec=float(q[2]),sep=np.linalg.norm(pts[idx[0]]-pos),corrected=dist[0],second=dist[1],dja=dj[0],filename=dj[1])
  for k in 'jh_mag z_spec z_peak_phot use_zgrism z_best_s z_best z_best_l95 z_best_u95 int_contam max_contam f_cover'.split():m[k]=float(f[k])
  for k in ['OIII','Ha','Hb','SIII']:
   if k+'_FLUX' in l.dtype.names and e[k+'_FLUX_ERR']>0:m[k]=float(e[k+'_FLUX']/e[k+'_FLUX_ERR'])
   else:m[k]=None
  rows.append(m)
 for m in rows:
  for key,u in zip(('base','alt'),cosmos):
   z0=m['z_best'];zs=[m['z_best_l95'],z0,m['z_best_u95']]
   m[key]=[u.lookback_time(zs).value.tolist(),u.comoving_distance(zs).value.tolist(),u.kpc_proper_per_arcmin(z0).value/60]
   for p in (rows[1],rows[3]):
    if m['tag']in 'BD':continue
    beta=1-u.comoving_distance(p['z_best']).value/m[key][1][1]
    sep=np.hypot(m['x']-p['x'],m['y']-p['y'])
    m[key].append([sep,beta,299792.458*np.sqrt(sep/(206264.806*4*np.pi*beta))])
  print(m['tag'],m['z_best'],np.round(m['base'][0],3),m['base'][3:],m['Ha'],m['OIII'])
 table('counterparts.csv',[{k:v for k,v in r.items()if k not in ('alt','base')}for r in rows])
 flux=[]
 for b in sorted(z,key=lambda k:int(k[:3])):
  fwhm=max(.08,.034*int(b[:3])/100)
  for beam in [.28,.40]:
   img=smooth(z[b],np.sqrt(beam**2-fwhm**2)/.1884,.92)
   random=[ap(img,.3,i,j) for i in range(-96,97,16) for j in range(-96,97,16) if np.hypot(i,j)>53]
   for m,(x,y)in zip(rows,positions/.08):
    v=[ap(img,.30,x+i,y+j)for i,j in [(0,0),(1,0),(-1,0),(0,1),(0,-1)]]
    flux.append(dict(tag=m['tag'],band=b,beam=beam,njy=v[0],lo=np.nanmin(v),hi=np.nanmax(v),sky=mad(random),cover=masks[b][122+round(y),122+round(x)]))
    if beam==.28:m.setdefault('sed',[]).append(round(v[0],2) if np.isfinite(v[0])else None)
 table('colors32.csv',flux)
 for m in rows:print(m['tag'],m['sed'])
 for k,bands in [('long',['444w','200w','090w']),('medium',['360m','210m','140m'])]:
  save([z[b][57:188,57:188]for b in bands],k,352,88)
 planes=[cal(p.stem,122,False)for p in sorted(R.glob('r014000106*.npz'))]
 z0=np.nanmedian([v-np.nanmedian(v)for v in planes],0)
 save([z0[57:188,57:188]]*3,'wfi',335,84)
 for filt in ['F140W','G141']:
  ims=[]
  for p in sorted(R.glob('uds-*-'+filt+'*.fits')):
   r,h=fits.getdata(p,header=True);x,y=WCS(h).world_to_pixel_values(*coords(ra,de,65,.08))
   t=map_coordinates(r,[y,x],order=1,cval=np.nan);ims.append(np.where(t!=0,t,np.nan))
  save([np.nanmedian(ims,0)if filt=='F140W' else ims[0]]*3,filt,320,82)
 dump('depth.json',dict(bands=sorted(z,key=lambda k:int(k[:3])),rows=rows,controls=ctrl,reg=regs))
if __name__=='__main__':run()
