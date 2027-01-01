from images33 import *
bands=['sii_flux_sub185a','match_sii_flux_sub185a','m33-fixbeam-20cm-filter-2018aug31','m33-fixbeam-6cm-filter-2018aug31','chandra_broad_flux','chandra_soft_flux','chandra_hard_flux']
if __name__=='__main__':
 with ThreadPoolExecutor(4)as t:list(t.map(lambda k:get(k+'.fits','https://sundog.stsci.edu/m33/images/'+k+'.fits'),bands))
