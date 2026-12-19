from center19 import *
from concurrent.futures import ThreadPoolExecutor
D=Path('vault21');ch.V=D
def fetch(r):
 k=r.product;row=pd.read_csv(R/'cloud_stars.csv').query('id==452').iloc[0]
 x,y=cv2.invertAffineTransform(np.array([[r.xx,r.xy,r.tx],[r.yx,r.yy,r.ty]])) @ [row.x,row.y,1.]
 w,off,W,H,_=ch.info(k)
 meta=pd.read_csv(R/'center_planes.csv').set_index('key').loc[k]
 assert hashlib.sha256(ch.chunk(k,0,115200)).hexdigest()==meta.header_hash
 a,b=w.all_world2pix(*world((x-200)*.11,(y-200)*.11,'sgrb'),0);a,b=float(a),float(b)
 N=int(np.ceil(.70/meta.step));i,j=round(a),round(b)
 start=off+4*W*(j-N);size=4*W*(N*2+1)
 raw=ch.chunk(k,start,size)
 z=np.frombuffer(raw,dtype='>f4').reshape(-1,W)[:,i-N:i+N+1].astype('f4')
 np.save(D/(r.layer+'.npy'),z)
 return [r.layer,k,meta.url,meta.date,start,size,hashlib.sha256(raw).hexdigest(),a-i+N,b-j+N,meta.step]
if __name__=='__main__':
 t=pd.read_csv(R/'cloud_frames.csv')
 with ThreadPoolExecutor(4) as pool:
  out=list(pool.map(fetch,t[t.layer.isin(['b212','b212a','b212b','b480','b480a','b480b'])].itertuples()))
 pd.DataFrame(out,columns='layer product url date start size sha x y step'.split()).to_csv(D/'receipts.csv',index=False)
