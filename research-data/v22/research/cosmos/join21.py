from skynodes import *
from brick21 import img
def detail():
 d=Path('vault21')
 p=pd.read_csv(d/'peaks.csv');q=pd.read_csv(d/'companions.csv')
 save('brick_peaks',p);save('webb_neighbors',q)
 x=p[(p['rank']==1)&p.band.isin([212,410,466])].pivot(index='id',columns='band',values=['east','north'])
 out=[]
 for a,b in [(212,410),(410,466)]:
  for n,r in x.iterrows():
   u,v=[r[k,b]-r[k,a] for k in ['east','north']];out.append([n,a,b,u,v,np.hypot(u,v)])
 t=pd.DataFrame(out,columns='id start end east north offset_arcsec'.split());save('brick_offsets',t)
 f=json.loads(Path('assets/brick21').read_text());f.update(details={k:img(z) for k,z in np.load(d/'detail.npz').items()},offsets=compact(t));pack('brick21',f)
 save('webb_revisit',pd.read_csv(d/'receipts.csv'))
 save('visitor_chemistry',pd.DataFrame([['3I','JWST NIRSpec',3.32,'CO2/H2O',8.,1.,'coma','https://arxiv.org/abs/2508.18209']],columns='object instrument au species ratio uncertainty sample reference'.split()))
if __name__=='__main__':detail()
