from pathlib import Path
import numpy as np,lzma,json
V=Path('vault19')
def write():
 a=np.load(V/'planes.npz')
 b=np.stack(list(a.values())).astype('<f4').view('u1').reshape(-1,4).T.copy()
 (V/'sky.keys').write_text(json.dumps(a.files))
 (V/'sky.xz').write_bytes(lzma.compress(b.tobytes(),preset=3))
 for k,v in read().items():assert v.tobytes()==a[k].tobytes()
def read():
 a=np.frombuffer(lzma.decompress((V/'sky.xz').read_bytes()),'u1').reshape(4,-1).T.copy().view('<f4').reshape(-1,401,401)
 return dict(zip(json.loads((V/'sky.keys').read_text()),a,strict=True))
if __name__=='__main__':write()
