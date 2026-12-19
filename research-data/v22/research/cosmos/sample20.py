from wfi20 import *
def acquire():
 get(downloads('sgrb').query("optical_element=='F213'"))
 b=pd.read_csv('records/roman_repeats.csv');out=[];images={}
 records=pd.concat([pd.read_csv('records/center_planes.csv'),pd.DataFrame([json.load(open(k)) for k in V.glob('sgrb*.json')])])
 for k,c in b.groupby('key'):
  r=records[records.key==k].iloc[0];p=V/r.url.split('=')[-1]
  if not p.exists():p=Path('vault19')/p.name
  assert hashlib.file_digest(p.open('rb'),'sha256').hexdigest()==r.digest
  with asdf.open(p) as f:
   v=f['roman'];m=v['meta'];w=m['wcs'];fac=float(m['photometry']['conversion_megajanskys']);a,dec=pts['sgrb']
   xx,yy=w.invert(a-(c.x.values-200)*.11/3600/np.cos(np.radians(dec)),dec-(c.y.values-200)*.11/3600,with_bounding_box=False)
   x0,y0=int(xx.min())-8,int(yy.min())-8
   s=np.s_[y0:int(yy.max())+9,x0:int(xx.max())+9];z=np.array(v['data'][s])*fac;z[np.array(v['dq'][s])&3>0]=np.nan
   for id,x,y in zip(c.id,xx,yy):
    i,j=round(x)-x0,round(y)-y0;out.append([k,id,x,y]);images[k+'_'+str(id)]=z[j-6:j+7,i-6:i+7]
   print(k,len(c),flush=True)
 np.savez_compressed(V/'native.npz',**images)
 pd.DataFrame(out,columns=['key','id','x','y']).to_csv(V/'locations.csv',index=False)
if __name__=='__main__':acquire()
