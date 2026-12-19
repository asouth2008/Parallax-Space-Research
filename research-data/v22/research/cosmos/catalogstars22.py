from pathlib import Path
import sources13
sources13.V=Path('vault22')
def search():
 t={}
 for x,y,n in [(266.532881,-28.703762,'68'),(266.534282,-28.702446,'24'),(266.835797,-28.376672,'452')]:
  for cat,v in [('var','B/vsx/vsx'),('vvv','II/348/vvv2'),('glimpse','II/293/glimpse'),('gaia','I/355/gaiadr3')]:
   t['us'+n+cat+'.tsv']='https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source='+v+'&-c='+str(x)+'%20'+str(y)+'&-c.rs=3&-out.add=_r&-sort=_r'
  t['near'+n+'sim.tsv']='https://simbad.cds.unistra.fr/simbad/sim-tap/sync?request=doQuery&lang=adql&format=tsv&query=SELECT%20main_id,ra,dec,otype%20FROM%20basic%20WHERE%201=CONTAINS(POINT(%27ICRS%27,ra,dec),CIRCLE(%27ICRS%27,'+str(x)+','+str(y)+',0.000556))'
 return t
if __name__=='__main__':sources13.fetch({k:v for k,v in search().items() })
