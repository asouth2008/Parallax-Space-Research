from tracks19 import *
def cat(t):
 p=pd.read_csv(V/'fritz.tsv',comment='#',sep='\t',low_memory=False).iloc[2:].apply(pd.to_numeric,errors='coerce')
 p=p[(p.Rad<14)&p.pmRA.notna()&p.pmDE.notna()].sort_values('Ksmag')
 return np.c_[200-(p.oRA*1000+p.pmRA*t)/35,200-(p.oDE*1000+p.pmDE*t)/35,p.pmRA,p.pmDE,p.recno,p.Rad,p.Ksmag,p.RVel]
if __name__=='__main__':
 for k in keys('sgr','f212n')+keys('sgr','f182m'):
  p=peaks(A[k],70)
  M,N,d=align(cat(dates[k]-2007),p,430)
  print(k,N,d,M)
