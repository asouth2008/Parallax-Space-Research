from astropy.table import Table
from astroquery.mast import MastMissions
import subprocess as sp,os,concurrent.futures as cf,sys
m=MastMissions(mission='roman_wfi')
pre=sys.argv[1] if len(sys.argv)>1 else ''
p=Table.read(pre+'products.ecsv')
def get(row):
 f=row['filename'];u=m._get_download_url(f)
 path=pre+f.split('_')[-2]+'_'+f.split('_')[-1]
 if os.path.isfile(path) and os.stat(path).st_size==row['size']:return
 print(u,flush=True)
 sp.run(['curl','--max-time','260','-fLsS',u,'-o',path])
 if os.path.isfile(path):print(path,os.stat(path).st_size,row['size'],flush=True)
with cf.ThreadPoolExecutor(5) as e:list(e.map(get,[r for r in p if r['file_suffix']=='_cat']+[r for r in p if r['file_suffix']=='_coadd']))
