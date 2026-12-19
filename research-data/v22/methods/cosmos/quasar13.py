from sources13 import *
if __name__=='__main__':
 tail='/viz-bin/asu-tsv?-source=VII/289/dr16q&-out.all&-c=175.984812%20%2B2.998551&-c.rs=2'
 fetch({'qso.tsv':'https://vizier.cfa.harvard.edu'+tail,'qsos.tsv':'https://vizier.cds.unistra.fr'+tail,'sdss.json':'https://skyserver.sdss.org/dr17/SkyServerWS/SearchTools/RadialSearch?ra=175.984812&dec=2.998551&radius=0.05&format=json'})
if __name__=='__main__':
 fetch({'dr17.fits':'https://data.sdss.org/sas/dr17/eboss/spectro/redux/v5_13_2/spectra/lite/4766/spec-4766-55677-0170.fits','dr16.fits':'https://data.sdss.org/sas/dr16/eboss/spectro/redux/v5_13_0/spectra/lite/4766/spec-4766-55677-0170.fits','dr12.fits':'https://data.sdss.org/sas/dr12/boss/spectro/redux/v5_7_0/spectra/4766/spec-4766-55677-0170.fits'})
