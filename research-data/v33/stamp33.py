from fields31 import *
from extra33 import read,plane,ThreadPoolExecutor
from scipy.ndimage import shift
from returns31 import ap
def main():
 q=json.load(open(O/'session.json'));top=q['top']
 r={t['fileSetName']:t for t in read('roman')}
 rows=list(csv.DictReader(open(O/'series.csv')))
 test=[i for i,t in enumerate(rows) if float(t['h'])>24 and np.isfinite(float(t['v']))]
 j=sorted(test,key=lambda i:float(rows[i]['prediction']))
 sel=j[:2]+j[-2:]
 def load(i):
  k=rows[i]['id'][:-12]
  plane(dict(r[k],search_pos=str(top['ra'])+' '+str(top['dec'])),'tile'+str(i))
 with ThreadPoolExecutor(3)as t:list(t.map(load,sel))
 stamps={};recheck=[]
 for i in sel:
  name='tile'+str(i)
  if not (R/(name+'.npz')).exists():continue
  z=cal(name,180,False)
  stamps[name]=z
  recheck.append(dict(seq=i,relative=float(rows[i]['v']),prediction=float(rows[i]['prediction']),central_DQ0=np.mean(np.load(R/(name+'.npz'))['mask'][746:755,746:755]==0),flux=ap(z,.32,0,0),wide=ap(z,.45,0,0)))
  save([smooth(z,1.25,.65)]*3,'tile'+str(i),155,64)
 a,b=[cal(p.stem,540,False) for p in sorted(R.glob('r01042*.npz'))]
 # F184 to F146 using matched peaks
 u=stars(a,.08);v=stars(b,.08);stats=reg(u,v)
 c=shift(b,(-stats['dy']/.08,-stats['dx']/.08),order=1,cval=np.nan)
 save([smooth(a,1,.65),smooth(c,1,.65),smooth(c,1,.65)],'pole',280,60)
 stamps['146']=c;stamps['184']=a
 grid(stamps,'rcal.jpg',250,3);print(stats,recheck)
 vals=np.array([float(x['suspectPSF']) for x in rows if float(x['suspectSep'])<.12 and float(x['iq'])==float(x['psfflag'])==0])
 from scipy.stats import spearmanr
 values=np.array([[float(x[k]) for x in rows]for k in ['x','y','v','h','prediction','large']])
 x,y,v,h,model,large=values
 m=np.isfinite(v)&(h>=24)
 losses=(v[m]-model[m])**2-(v[m]-1)**2
 rng=np.random.default_rng(33);p=np.array_split(losses,12)
 boot=np.mean(np.stack([np.mean(k) for k in p])[rng.integers(0,12,(5000,12))],axis=1)/np.mean((v[m]-1)**2)
 print(m.sum(),np.percentile(boot,[2.5,97.5]))
 dump('cal.json',dict(pole=stats,tiles=recheck,h=[len(v)-int(m.sum()),m.sum()],i532=np.percentile(vals,[16,50,84]).tolist(),rho=[spearmanr(j[m],v[m]).statistic for j in [x,y,model]],loss=np.percentile(boot,[2.5,97.5]).tolist()))
if __name__=='__main__':main()
