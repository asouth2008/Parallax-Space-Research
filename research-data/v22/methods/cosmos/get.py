import concurrent.futures as cf,subprocess as sp,os
def parallel(urls):
 def get(k):
  u=urls[k]
  dest='raw/'+k
  open(dest+'.url','w').write(u)
  r=sp.run(['curl','-LfSs','--max-time','160','--retry','1',u,'-o',dest])
  print(k,r.returncode,os.path.getsize(dest) if os.path.exists(dest) else 0,flush=True)
 with cf.ThreadPoolExecutor(7) as ex:list(ex.map(get,urls))
def viz(s,n=3):return 'https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source='+s+'&-out.max='+str(n)
if __name__=='__main__':
 d={s:viz(u) for s,u in dict(near='J/A+A/674/A19',gc='J/A+A/640/A1',local='J/AJ/144/4',gal='J/ApJS/199/26',qso='J/ApJS/259/20',jades='J/A+A/682/A94',cns='J/A+A/670/A19').items()}
 d.update({'planet'+str(i):'https://planetarymaps.usgs.gov/mosaic/'+v for i,v in enumerate([])})
 d.update({'lgcode':'https://raw.githubusercontent.com/aphearin/LocalGroupHaloProps/master/README.md','lgg':'https://www.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/files/vospace/alanmcconnachie/ddd/LocalGroupGalaxies.dat','galaxies':'https://raw.githubusercontent.com/astronexus/HYG-Database/main/athyg_v3/README.md','gc2':'https://raw.githubusercontent.com/henrysky/astroNN/master/README.rst'})
 parallel(d)
