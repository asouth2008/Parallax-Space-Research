"""Audit the row / column swap in the v32 south field against actual detector catalogs and image stamps."""
from fields31 import *
from returns31 import ap
import pyarrow.parquet as pq
def main():
 a=json.load(open(B/'v32/south.json'));y,x=a['worst'][:2];cs=np.cos(np.deg2rad(a['dec']))
 ra,dec=a['ra']-x*.08/3600/cs,a['dec']-y*.08/3600
 other=next(csv.DictReader(open(B/'v32/checksouth.csv')));u,v=float(other['ra']),float(other['dec'])
 sep=lambda a,b:np.hypot((a-ra)*cs,b-dec)*3600
 t=list(csv.DictReader(open(B/'v32/south.csv')))
 j=np.argmin([sep(float(r['ra']),float(r['dec']))for r in t]);o=t[j]
 q=np.array([float(o['nJy'+str(i)])for i in range(4)])
 check=q/np.median(q)/a['zero'];assert np.allclose(check,a['worst'][2:],atol=.00001)
 print('correct',ra,dec,j,q,check,sep(u,v))
 out=[]
 for i,row in enumerate(csv.DictReader(open(O/'series.csv'))):
  p=R/row['id'];t=pq.read_table(p,columns=['ra','dec','psf_flux','image_flags'])
  s=sep(t['ra'].to_numpy(),t['dec'].to_numpy());k=int(np.nanargmin(s))
  out.append(dict(seq=i,nearest=s[k],neighborFlux=t['psf_flux'][k].as_py(),neighborFlag=t['image_flags'][k].as_py()))
 print('within',sum(r['nearest']<.12 for r in out),np.percentile([r['nearest']for r in out],[0,50,100]))
 table('swap.csv',out)
 images=[];info=[]
 for p in sorted(R.glob('r01098*.npz')):
  data=np.load(p);m=json.loads(str(data['meta']))
  dy=(m['dec']-dec)*3600/.08;dx=(m['ra']-ra)*cs*3600/.08
  z=cal(p.stem,450,False);a0=round(dy)+450;b0=round(dx)+450
  img=z[a0-110:a0+111,b0-110:b0+111]
  images.append(img)
  info.append(dict(id=m['id'],r32=ap(z,.32,dx,dy),r45=ap(z,.45,dx,dy)))
 print(info[:2])
 grid({str(j):t for j,t in enumerate(images)},'swap.jpg',160,4)
 z=np.nanmedian(images,axis=0)
 save([z]*3,'swap',264,77)
 dump('swap.json',dict(ra=ra,dec=dec,j=j,raw=q.tolist(),screen=check.tolist(),sep=sep(u,v),matches=sum(r['nearest']<.12 for r in out),info=info))
if __name__=='__main__':main()
