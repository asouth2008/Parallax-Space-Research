"""Check for plate rotation, scale and shear using non-echo stars."""
from fields31 import *
def main():
 rays=json.load(open(O/'rays.json'));rows=[]
 for f in rays[::2]:
  x,y=[stars(sw('jw08527-o0%d*f[02]'%q)[0],.08)[:,:2]for q in (f['start'],f['end'])]
  d,j=cKDTree(y).query(x);m=(d<.12)&(cKDTree(x).query(y)[1][j]==np.arange(len(x)))
  A=np.c_[x[m]-28,np.ones(sum(m))];B=y[j[m]]-x[m]
  use=np.ones(len(A),bool)
  for i in range(4):
   coef=np.linalg.lstsq(A[use],B[use],rcond=None)[0];err=np.linalg.norm(B-A@coef,axis=1)
   use=err<=np.percentile(err,85)
  r=np.array([[a,b]for a in [-25,25]for b in [-25,25]])
  rows.append(dict(start=f['start'],end=f['end'],n=int(sum(use)),p50=np.median(err),p90=np.percentile(err,90),translation=coef[-1].tolist(),gradient=coef[:2].tolist(),maxcorner=np.max(np.linalg.norm(r@coef[:2],axis=1)),angle_deg=np.rad2deg((coef[0,1]-coef[1,0])/2)))
  print(f['start'],rows[-1]['maxcorner'],rows[-1]['p50'],rows[-1]['angle_deg'])
 q=rays[0];v=rays[6]
 proj=np.array(q['shift'])*v['days']/q['days']
 print('transfer',proj,v['shift'],np.linalg.norm(proj-v['shift']))
 dump('plates.json',rows)
if __name__=='__main__':main()
