from skynodes import *
import sources13,tempfile
D=Path('vault22')
def extract():
 t=pd.read_csv(R/'brick_visits.csv');u=pd.read_csv(D/'positions.csv');z=np.load(D/'stamps.npz')['img'];out=np.full_like(z,np.nan)
 for k in [213,184]:
  for r in t[t.visit.str.startswith('F'+str(k))].iloc[::-1].itertuples():
   with tempfile.TemporaryDirectory() as temp:
    name=r.url.split('=')[-1];sources13.V=Path(temp);sources13.get((name,r.url));p=Path(temp)/name
    assert hashlib.file_digest(p.open('rb'),'sha256').hexdigest()==r.sha
    with asdf.open(p) as f:
     v=f['roman'];print(r.visit,list(v.keys()),flush=True)
     if 'dumo' not in v:return
     a=v['dumo'];fac=float(v['meta']['photometry']['conversion_megajanskys']);print(a.shape,a.dtype,fac,flush=True)
     for q in u[u.visit==r.visit].itertuples():
      x,y=round(q.x),round(q.y)
      b=np.asarray(a[y-7:y+8,x-7:x+8])*fac
      out[q.Index]=b
      if q.id in [24,68]:print(q.id,np.nanmin(b),np.nanmax(b),np.nansum(b[5:10,5:10]),np.nansum(z[q.Index,5:10,5:10]),flush=True)
     np.savez_compressed(D/'dumo.npz',dumo=out)
if __name__=='__main__':extract()
