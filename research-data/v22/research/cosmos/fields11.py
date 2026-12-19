from get10band import *
def fetchdeep():
 sel=[r for r in Table.read(P/'cw.ecsv') if r['proposal_id']=='1727' and r['obs_id'][9:12] in ('058','056','093','156','091','054') and r['filters'] in ['F115W','F444W']]
 print(len(sel),flush=True)
 with cf.ThreadPoolExecutor(4) as pool:list(pool.map(pull,sel))
if __name__=='__main__':fetchdeep()
