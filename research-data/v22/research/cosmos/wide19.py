from survey19 import *
def requests19():
 a={}
 for cat,v in [('vvv','II/348/vvv2'),('glimpse','II/293/glimpse'),('2mass','II/246/out'),('var','B/vsx/vsx'),('gal','J/A%2BA/629/A9')]:
  a['field'+cat+'.tsv']='https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source='+v+'&-c=266.84%20-28.38&-c.rs=36&-out.add=_r&-sort=_r&-out.max=10000'
 return a
if __name__=='__main__':sources13.fetch(requests19())
