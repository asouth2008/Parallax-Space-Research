from center19 import *
out={}
for r in pd.read_csv('records/cloud_frames.csv').itertuples():
 if r.layer[:4] in ['b212','b480']:
  w=ch.info(r.product)[0];out[r.layer]=(np.linalg.inv(w.pixel_scale_matrix)@np.diag([-1.,-1.])/3600).tolist()
(V/'orientation.txt').write_text(json.dumps(out))
