"""Independent numerical checks of distributed measurements. Run beside the v30 snapshot."""
from pathlib import Path
import json,sqlite3,csv,sys,math,hashlib
import numpy as np
from scipy.stats import rankdata
from datetime import datetime
here=Path(__file__).resolve().parent
read=lambda n:np.genfromtxt(here/(n+'.csv'),names=True,delimiter=',',dtype=None,encoding='utf-8')
js=lambda n:json.load(open(here/(n+'.json')))
def corr(a,b):return np.corrcoef(a,b)[0,1]
def rho(a,b):return corr(rankdata(a),rankdata(b))
def near(a,b,tol=2e-5):assert np.allclose(a,b,atol=tol,rtol=0),(a,b)
# Test the path sum and equal-depth projection without using the analysis functions.
e=js('light');d,z,r=e['z'];a=e['scores'][-2];t=datetime.fromisoformat(a['utc2']);year=2000+(t-datetime(2000,1,1,12)).total_seconds()/31557600
near(d+np.hypot(z,r)-3400,(year-1680)*.30660139,1.e-6)
near(d*np.sin(e['theta']),r)
for m in e['scores'][::2]:
 x=(np.argmax(m['curve'])-16)*.08;near(x,m['peak'])
v=read('direction')
for k in ['base','wide']:
 u=v[v['mask']==k];assert (u['transfer']>u['fixed']).sum()==15
 assert (u['transfer']>np.max([u[x] for x in ['fixed','reverse','side','side2','sheet']],0)).sum()==11
print('Light path and direction checks pass')
for i,k in enumerate(['mline','nline']):
 a=read(k);s=js('material')[2*i]
 near(rho(a['pa'],a['co']),s['co'],.0001);near(rho(a['pa'],a['heat']),s['mid'],.0001)
 y=(a['f187']-.25*a['f150']-.75*a['f200'])/.9625;near(y,a['pa'])
 r=np.log(a['radius']);f=js('frozen')['coef']
 pred=np.exp(f[0]+r*(f[1]+f[2]*r)+f[3]*np.log(a['f770c'])+f[4]*np.log(a['ratio']))
 near(a['pred']/pred,1,2.e-5)
 if i:assert min(a['radius'])>28 and s['supported']==0
 print(k,len(a),rho(a['pa'],a['co']),rho(a['pa'],a['heat']),np.median(pred/a['co']))
# Direct 10 by 10 fractional pixel area for registered difference stamps.
b=np.load(here/'stamps.npz');y,x=np.indices((35,35))-17;r=np.sqrt(x*x+y*y)*.08
for t in js('transient'):
 z=b[t['end']]-b[t['start']];sky=np.nanmedian(z[(r>=.55)&(r<.88)])
 for radius,ref in zip([.2,.3,.44],t['delta']):
  w=sum(np.hypot(x+i,y+j)<radius/.08 for i in (np.arange(10)-4.5)/10 for j in (np.arange(10)-4.5)/10)
  near(np.nansum(w*(z-sky))*(.08/206264.806)**2*1.e13,ref,.001)
 u=read('blank');delta=u[u['pair']==t['end']+t['start']]['diff']
 near(1.4826*np.median(abs(delta-np.median(delta))),t['mad'])
p=js('phase');q=read('forecast');u=-np.cos(2*np.pi*(q['minute']-p['minUT'])/p['period'])
near(corr(u,q['psf_flux']/q['zero']),p['tests'][0][0])
near(np.median(np.load(here/'checks.npz')['stars'],1),q['zero'])
print('Directional controls, aperture sums, background spreads and phase score verified')
if len(sys.argv)>1:
 db=sqlite3.connect(Path(sys.argv[1]).resolve().as_uri()+'?mode=ro',uri=True)
 print(db.execute('SELECT tag,round(f444_f200,3) FROM colors31 WHERE beam=.28').fetchall())
 for k in ['mline','nline','knots','products','forecast','public','deep','epochs']:
  assert len(list(csv.DictReader(open(here/(k+".csv")))))==db.execute('SELECT count(*) FROM '+k+'31').fetchone()[0]
 print('Table counts agree')
