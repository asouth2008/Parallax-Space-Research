from recover11 import pull as romanpull
import csv,concurrent.futures as cf
def roman12():
 for i,r in enumerate(csv.DictReader(open('records/manifest.csv'))):
  if i in [369,370,373,374,410,411]:yield tuple(r[k].replace('cat.parquet','coadd.asdf') for k in ['download','name'])
def webb12():
 from fields11 import Table,P,pull
 tile=['056','093','156','058','054','091']
 t=Table.read(P/'cw.ecsv')
 for _ in range(2):
  sel=[r for r in t if r['proposal_id']=='1727' and r['obs_id'][9:12] in tile and r['filters'] in ['F150W','F277W','F115W','F444W']]
  with cf.ThreadPoolExecutor(6) as a:list(a.map(pull,sorted(sel,key=lambda r:tile.index(r['obs_id'][9:12]))))
if __name__=='__main__':
 with cf.ThreadPoolExecutor(3) as p:
  work=[p.submit(romanpull,t) for t in roman12()]
  webb12()
