from scan18 import *
ids={66:'009836149',67:'009532052'}
import sources13,requests,re
sources13.V=V
def photo(n):
 k=ids[n];x,y=pts['cold'] if n==66 else (294.1533505,46.1663976)
 l='https://archive.stsci.edu/missions/kepler/target_pixel_files/'+k[:4]+'/'+k+'/'
 return {str(n)+'dir':l,str(n)+'ps':'https://ps1images.stsci.edu/cgi-bin/ps1filenames.py?ra='+str(x)+'&dec='+str(y)+'&filters=grizy&type=stack&format=csv',str(n)+'fop':'https://exofop.ipac.caltech.edu/kepler/edit_target.php?id='+str(int(k)),str(n)+'near':'https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/mean.csv?ra='+str(x)+'&dec='+str(y)+'&radius=0.004&nDetections.gte=1'}
def targets(n):
 f=str(n)+'dir';d=V/f;url=photo(n)[f]
 if not d.exists():return {}
 return {k:url+k for k in sorted(set(re.findall('kplr[0-9]+-[0-9]+_lpd-targ.fits.gz',d.read_text())))}
if __name__=='__main__':
 sources13.fetch({**photo(66),**photo(67)})
 sources13.fetch({**targets(66),**targets(67)})
