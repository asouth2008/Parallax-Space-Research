from galaxy18 import *
V=Path('vault20');V.mkdir(exist_ok=True);find16.V=V;sources13.V=V
pts.update(arches=(266.4604,-28.8222),pistol=(266.56254,-28.83986),brick=(266.535,-28.705),sgrc=(265.99,-29.46),m17=(275.11,-16.17),m16=(274.7,-13.8),ic342=(56.702,-68.056),ngc1566=(65.002,-54.937),ngc7496=(347.448,-43.428),m83=(204.254,-29.865),m51=(202.47,47.195),ngc1365=(53.401,-36.14),m87=(187.706,12.39),m82=(148.969,69.679),m74=(24.174,15.784),sgrb=(266.84,-28.38))
pts['ic342']=(56.702,68.096)
def request(n,k):
 try:
  s=SkyCoord(*pts[n],unit='deg');p=V/(n+k+'.ecsv')
  if p.exists():return
  if k=='roman':t=MastMissions(mission='roman_wfi').query_region(s,radius=3*u.arcsec,limit=4000)
  else:t=Observations.query_criteria(coordinates=s,radius='0.003 deg',obs_collection=k)
  t.write(p,overwrite=True);print(n,k,len(t),flush=True)
 except Exception as e:print(n,k,str(e)[:93],flush=True)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(5) as tp:
  for n in list(pts)[list(pts).index('arches'):]+['sgrb']:
   for k in (['roman','JWST','HST'] if n in ('pistol','brick','sgrc','arches','sgrb') else ['roman']):tp.submit(request,n,k)
