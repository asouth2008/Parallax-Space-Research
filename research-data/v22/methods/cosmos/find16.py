from scan15 import *
import sources13
V=Path('vault16');sources13.V=V
pts=dict(m13=(250.4218,36.4613),fornax=(50.6738,-37.2082),orion=(83.8185,-5.3897),abell=(52.52,-52.54),n300=(13.774655136,-37.69247394),lmc=(83.867,-69.269))
def scan(names):
 for n in names:
  s=SkyCoord(*pts[n],unit='deg')
  for k in (['HST'] if n=='n300' else ['JWST','roman']):
   try:
    f=V/(n+k+'.ecsv')
    if f.exists():continue
    if k=='roman':t=MastMissions(mission='roman_wfi').query_region(s,radius=3*u.arcsec,limit=4000)
    else:t=Observations.query_criteria(coordinates=s,radius='0.002 deg',obs_collection=k)
    t.write(f,overwrite=True);print(n,k,len(t),flush=True)
   except Exception as e:print(n,k,str(e)[:140],flush=True)
def read(k):return Table.read(V/(k+'.ecsv')).to_pandas()
if __name__=='__main__':scan(sys.argv[1:])
