from matched12 import *
def check(i,key,base,kern):
 out=[]
 for method,n in [('native',-1),('matched',0),('even',1),('odd',2)]:
  if key.startswith('R') and n>=0:continue
  z=base.astype(float)
  if n>=0:
   kernel=reduce(lambda a,b:fftconvolve(a,b),[kern[k][n] for k in bb if k!=key])
   z=np.array([fftconvolve(np.nan_to_num(v),kernel,'same') for v in z])
   z[~np.isfinite(base).all((1,2))]=np.nan
  offsets=[(0,0),(1,0),(-1,0),(0,1),(0,-1)]
  for rad in [.25,.4]:
   zz=np.vstack([np.roll(z,(-dy,-dx),axis=(1,2)) for dx,dy in offsets])
   a,bk=analyze(zz,rad)['center_minus_ring'].reshape(-1,2).T
   trial=np.divide(bk[:,None],a[None,:])
   good=(a>0).all() and (bk>0).all()
   out.append(dict(pair=i,band=key,method=method,radius=rad,ratio=trial[0,0] if a[0]>0 and bk[0]>0 else np.nan,common_min=trial.diagonal().min() if good else np.nan,common_max=trial.diagonal().max() if good else np.nan,independent_min=trial.min() if good else np.nan,independent_max=trial.max() if good else np.nan))
 return out
def capture():
 data,frames=build()
 kern={k:np.stack(psf(v,k,ids)[0]) for k,(v,ids) in data.items()}
 bundle={'kernel_'+k:v for k,v in kern.items()}
 rows=[]
 for key in [*bb,'R370','R374','R411','R413','R410','R412']:
  if key in ('R413','R412'):V=np.load(C/('F158.npz' if key=='R413' else 'F106.npz'))['V']
  elif key.startswith('R'):V=np.load(C/(key+'.npy'),mmap_mode='r')
  else:V=data[key][0]
  for i,r in pairs.iterrows():
   base=V[[r.i,r.j]]
   if i in [4,5]:bundle['pair%d_'%i+key]=base
   rows.extend(check(i,key,base,kern))
 np.savez('vault12/pair_grids.npz',**bundle)
 save('center_trials',pd.DataFrame(rows))
 d=json.loads(Path('assets/pairStack').read_text())
 d['sensitivity']=compact(pd.DataFrame(rows),6)
 pack('pairStack',d)
def replay():
 d=np.load('vault12/pair_grids.npz')
 kern={k:d['kernel_'+k] for k in bb}
 out=[]
 for name in d.files:
  if name.startswith('pair'):out.extend(check(int(name[4]),name[6:],d[name],kern))
 cols=['pair','band','method','radius']
 obs=pd.DataFrame(out).set_index(cols).sort_index()
 ref=pd.read_csv(R/'center_trials.csv').query('pair in [4,5]').set_index(cols).sort_index()
 pd.testing.assert_frame_equal(obs,ref,atol=1e-9,rtol=1e-9)
 a=pd.read_csv(R/'matched_pairs.csv').set_index(cols).sort_index()
 b=pd.read_csv(R/'center_trials.csv').set_index(cols).sort_index()
 pd.testing.assert_series_equal(a.ratio,b.ratio,atol=1e-9,rtol=1e-9)
 print('Verified',len(out),'offline replays and',len(a),'table links')
 print(obs.query('method=="matched"').round(3))
if __name__=='__main__':
 import sys
 if '--capture' in sys.argv:capture()
 replay()
