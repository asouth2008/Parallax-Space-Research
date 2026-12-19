from find16 import *
pts['disk']=(83.7975,-5.40722)
if __name__=='__main__':
 import concurrent.futures
 def get(k):
  s=SkyCoord(*pts['disk'],unit='deg')
  if k=='roman':t=MastMissions(mission='roman_wfi').query_region(s,radius=2*u.arcsec,limit=3000)
  else:t=Observations.query_criteria(coordinates=s,radius='0.003 deg',obs_collection=k)
  t.write(V/('disk'+k+'.ecsv'),overwrite=True);print(k,len(t),flush=True)
 with concurrent.futures.ThreadPoolExecutor(3) as e:list(e.map(get,['roman','JWST','HST']))
