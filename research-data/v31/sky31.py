from fields31 import *
def uds():
 z={'R'+str(i):cal('uds'+str(i),330,False) for i in [0,1,3,5,7,9,13]}
 for p in sorted(R.glob('jw01837*.meta')):
  if p.with_suffix('.wht').exists():
   a,w=sw(p,n=330);z['J'+p.stem[11]+p.stem[-4:]]=a
   print(p.stem,np.isfinite(a).mean(),np.nanpercentile(a,[15,50,95]),flush=True)
 grid(z,'uds.jpg',265,4)
 # select three independently positioned Roman detections with robust background subtraction
 def peaks(z,sd,nsig):
  v=smooth(z,sd,.8)-smooth(z,7,.6)
  v=np.nan_to_num((v-np.nanmedian(v))/mad(v))
  y,x=np.where((v==maximum_filter(v,5))&(v>nsig));m=np.maximum(abs(y-330),abs(x-330))<310
  return np.c_[y[m],x[m]].astype(float)
 rr=[peaks(z['R'+str(i)],1.25,5) for i in [1,5,7]]
 A=rr[1];d0=cKDTree(rr[0]).query(A)[0];d2=cKDTree(rr[2]).query(A)[0]
 R0=A[(d0<3)&(d2<3)]
 save([z['R13'],np.nanmedian([z['R1'],z['R5'],z['R7']],axis=0),z['R3']],'uds',390,80)
 print([len(t) for t in rr],len(R0))
 for band in ['090w','200w','444w']:
  z['W'+band]=np.nanmedian([v-np.nanmedian(v) for k,v in z.items()if k.startswith('J') and k.endswith(band)],axis=0)
 grid({k:a[23:175,268:420]for k,a in z.items() if k.startswith('W') or k in ('R1','R5','R7')},'arc.jpg',288)
 rows=[];results=[];ref0=R0.copy()
 for k,v in z.items():
  if k[0]!='W':continue
  R0=ref0[gf(np.isfinite(v)*1.,5)[tuple(ref0.astype(int).T)]>.95]
  J=peaks(v,.8,6);tree=cKDTree(J)
  d,j=tree.query(R0);ref=(d<3);dy,dx=np.median((J[j]-R0)[ref],0)
  ctrl=[int(np.sum(tree.query(R0+s)[0]<3)) for s in [[30,0],[-30,0],[0,30],[0,-30]]]
  print(k,len(J),len(R0),sum(ref),np.median(d[ref])*.08,dy*.08,dx*.08,ctrl)
  results.append(dict(key=k,N=len(J),n=len(R0),hits=int(sum(ref)),med=np.median(d[ref])*.08,ctrl=ctrl))
  for (y,x),sep,(sy,sx)in zip(R0,d,J[j]):
   rows.append(dict(band=k,x=x,y=y,ra=34.4-(x-330)*.08/(3600*np.cos(np.deg2rad(-5.2))),dec=-5.2-(y-330)*.08/3600,jx=sx,jy=sy,sep=sep*.08))
 if rows:table('deep.csv',rows)
 if True:
  save([z['W444w'],z['W200w'],z['W090w']],'primer',390,83)
  save([z[k][23:175,268:420]for k in ['W444w','W200w','W090w']],'arc',300,85)
 dump('deep.json',dict(ref=ref0.tolist(),scores=results))
if __name__=='__main__':uds()
