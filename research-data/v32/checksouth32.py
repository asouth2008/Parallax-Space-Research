from images32 import read,get,run,ThreadPoolExecutor,sha
from fields31 import *
import pyarrow.parquet as pq
def main():
 q=json.load(open(O/'south.json'));x,y=q['worst'][:2]
 cos=np.cos(np.deg2rad(q['dec']));ra=q['ra']-x*.08/3600/cos;dec=q['dec']-y*.08/3600
 s=[r for r in read('roman')if r['exposure_start_time']>='2026-12-29'and r['program']==1098]
 url='https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/'
 tags=[r['fileSetName']+'_cat.parquet'for r in s]
 with ThreadPoolExecutor(4)as a:list(a.map(run,[(get,t,url+t)for t in tags]))
 a=np.genfromtxt(O/'south.csv',names=True,delimiter=',')
 xy=np.c_[(a['ra']-ra)*cos,a['dec']-dec]*3600;k=np.linalg.norm(xy,axis=1).argmin()
 print('worst',ra,dec,k)
 out=[];M=[];F=[];D=[]
 for tag,t in zip(tags,s):
  p=R/tag
  if not p.exists():continue
  cols=['ra','dec','psf_flux','psf_flux_err','aper02_flux','aper04_flux','image_flags','x_psf','y_psf','nn_distance']
  m={k:q.to_numpy()for k,q in zip(cols,pq.read_table(p,columns=cols).columns)}
  z=np.c_[(m['ra']-ra)*cos,m['dec']-dec]*3600
  d,j=cKDTree(z).query(xy)
  print(tag[21:25],sum(d<.12),d[k],m['psf_flux'][j[k]],m['image_flags'][j[k]],m['nn_distance'][j[k]])
  out.append(dict(id=tag,url=url+tag,sha256=sha(p),start=t['exposure_start_time'],end=t['exposure_end_time'],filedate=t['filedate'],context=t['crds_context'],sep=d[k],**{b:m[b][j[k]]for b in cols}))
  M.append(m['psf_flux'][j]);F.append(m['image_flags'][j]);D.append(d)
 if not out:return
 table('checksouth.csv',out);M=np.array(M).T;F=np.array(F).T;D=np.array(D).T
 sel=(D.max(1)<.1)&(F.max(1)==0)&(M.min(1)>0);print(sum(sel),'strict')
 if sum(sel)>0:
  r=M[sel]/np.median(M[sel],1)[:,None];r=r/np.median(r,0);u=r[:,0]-np.median(r[:,1:],1)
  tab=[dict(idx=int(i),spread=mad(v),early=v[0],late=np.median(v[1:]),rel=np.round(v,6).tolist())for i,v in zip(np.where(sel)[0],r)]
  dump('strict.json',tab);print('strict',mad(u),np.percentile(abs(u),[50,90,100]),'maxMAD',max(t['spread']for t in tab))
   # stamps at suspect position
 ims={}
 for p in sorted(R.glob('r01098*.npz')):
  z=cal(p.stem,600,False);i=int(x+600);j=int(y+600);ims[p.stem[21:25]]=z[j-25:j+26,i-25:i+26]
 grid(ims,'suspect.jpg',185,4)
if __name__=='__main__':main()
