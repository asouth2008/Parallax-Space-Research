from skynodes import *
def more():
 fields=[]
 for name,x,y,k in [('Arches core',266.4604,-28.8222,7),('Quintuplet field',266.56254,-28.83986,8)]:
  c=SkyCoord(x,y,unit='deg').galactic
  fields.append([name,2,x,y,8000*1.02927125e8,8000,'field',k,c.l.deg,c.b.deg])
 t=pd.DataFrame(fields,columns='name zone ra dec seconds pc source idx l b'.split())
 save('cluster_sightlines',t);pack('sky20',compact(t,8))
if __name__=='__main__':more()
