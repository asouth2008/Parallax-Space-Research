"""Render false colour from calibrated, registered planes. Quantify M51 arm contrast."""
from planes29 import *
from scipy.stats import spearmanr
from astropy.time import Time
from fetch29 import sha
from collections import Counter
def smooth(a,sig):
 mask=np.isfinite(a);w=gaussian_filter(mask*1.,sig)
 return np.where(w>.79,gaussian_filter(np.where(mask,a,0.),sig)/w,np.nan)
def products():
 rec=[];queries={}
 for k in ['rgoal','rfresh','rfile','jfresh','j51','j604','j31','j32','j205']:
  p=raw/(k+'.json');a=json.loads(p.read_text());rows=a.get('data',a.get('results'))
  queries[k]=dict(count=len(rows),hash=sha(p),programs=dict(Counter(str(r.get('program',r.get('proposal_id'))) for r in rows)))
  if k[0]=='j':rec+=rows
  if k=='jfresh':tab('webb.csv',[{z:r[z] for z in ['obs_id','proposal_id','target_name','filters','t_min','t_max','t_obs_release','s_ra','s_dec','dataRights']} for r in rows])
 dump('inventory29',queries)
 print('queries',[(k,v['count']) for k,v in queries.items()])
 records={r['obs_id']:r for r in rec}
 data={}
 for p in sorted(raw.glob('*.meta')):
  r=json.loads(p.read_text());q=records.get(p.stem);k={'01783':'m','03435':'m','06555':'n','06827':'q','09622':'b'}[p.name[2:7]]+p.stem.split('f')[-1][:-1]
  r['release']=Time(q['t_obs_release'],format='mjd').isot if q else None
  data[k]=r
 for p in sorted(raw.glob('m*.npz')):
  r=json.loads(str(np.load(p)['meta']));data[p.stem]=dict(r,release=None)
 tab('products.csv',[dict(tag=k,**{j:r.get(j) for j in ['id','ra','dec','start','end','created','filedate','release','context','version','unit','sha256','bytes','head','headerBytes','byte0','byte1','conv','url']}) for k,r in sorted(data.items())])
 print('dates',[(k,d['start'][:10],str(d['release'])[:10]) for k,d in data.items()])
 dump('sources.json',{p.name:sha(p) for p in list(raw.glob('*.fits'))+[raw/(k+'.pdf') for k in ['pn','ha','phat','hi2','map']]+[raw/'pn.tsv',raw/'sanders.tsv']})
 return data
def field(a):
 # radius-controlled common sampling on 1.20 arcsec centers, shift tests and angular controls
 x,y=np.meshgrid(np.arange(-300,301,15),np.arange(-300,301,15))
 r=np.hypot(x,y)*.08;mask=(r>=4)&(r<24)
 def detrend(z):
  z=z.copy()
  for j in range(4,24,2):
   w=(j<=r)&(r<j+2);z[w]-=np.nanmedian(z[w])
  return z
 tests=[];mark=None
 for sig in [3.2,6.4]:
  A,B,C=[smooth(a[k],sig) for k in ('m062','m158','m770')]
  color=detrend(np.log(B[350+y,350+x]/A[350+y,350+x]))
  test=lambda dx,dy:detrend(np.log(C[350+y+dy,350+x+dx]))
  ir=test(0,0)
  def corr(z):
   w=mask&np.isfinite(z+color)
   return float(spearmanr(z[w],color[w]).statistic)
  rho=corr(ir);rot=[corr(np.rot90(ir,j)) for j in [1,2,3]]
  offsets=[corr(test(i,j)) for i,j in [(3,0),(-3,0),(0,3),(0,-3),(25,0),(-25,0),(0,25),(0,-25)]]
  use=mask&np.isfinite(color+ir)
  if mark is None:
   idx=np.nanargmax(np.where(use,color+ir,np.nan));u,v=x.flat[idx],y.flat[idx]
   mark=[202.469-u*.08/3600/np.cos(np.deg2rad(47.195)),47.195-v*.08/3600,int(u),int(v)]
   tab('lanes.csv',[dict(dxEast=-i*.08,dyNorth=-j*.08,lnColor=c,lnIR=z) for i,j,c,z in zip(x[use],y[use],color[use],ir[use])])
  tests.append(dict(sigma=sig,n=int(use.sum()),rho=rho,rot=rot,offset=offsets))
 print(mark,tests)
 return dict(mark=mark,tests=tests)
def images29():
 a=dict(np.load(raw/'planes.npz'));refs=products();stats=field(a)
 dest=out/'figures';dest.mkdir(exist_ok=True)
 groups=[('mR','m213 m158 m062','Roman   2.13 / 1.58 / 0.62'),('mW','m770 m335 m115','Webb   7.7 / 3.35 / 1.15'),('nW','n335 n200 n187','Webb   3.35 / 2.00 / 1.87'),('nI','n1130 n770 n335','Webb   11.3 / 7.7 / 3.35'),('qW','q1800 q1280 q1280','Webb   18 / 12.8 / 12.8'),('bW','b2100 b1000 b770','Webb   21 / 10 / 7.7')]
 rows=[]
 for name,keys,desc in groups:
  ra,dec=[refs[keys.split()[0]][j] for j in ('ra','dec')]
  rawplanes=[a[k] for k in keys.split()]
  if name=='mR':rawplanes=[smooth(z,1.2) for z in rawplanes]
  im=pic(rawplanes,546);draw=ImageDraw.Draw(im)
  def label(x,y,t):draw.text((x,y),t,font_size=17,fill='#f1f8ff',stroke_width=2,stroke_fill='#001023')
  label(12,9,desc+' um');label(404,9,'N up   E left')
  label(12,513,'ICRS  %.6f   %+.6f'%(ra,dec));draw.line((423,525,520,525),fill='white',width=3);label(451,500,'10"')
  u,v=stats['mark'][2:] if name.startswith('m') else (0,0)
  X,Y=273+u*546/701,273+v*546/701
  for j in range(4):draw.arc((X-11,Y-11,X+11,Y+11),90*j+12,90*j+77,fill='#84ffcb',width=2)
  im.save(dest/(name+'.jpg'),quality=88)
  rows.append(dict(name=name,bands=keys,label=desc,ra=ra,dec=dec))
 dump('picture.json',dict(**stats,groups=rows,refs=refs))
if __name__=='__main__':images29()
