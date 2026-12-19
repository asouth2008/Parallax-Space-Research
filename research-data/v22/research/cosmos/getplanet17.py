from hosts17 import *
ids={66:'009836149',67:'009532052'}
def kep(n,t):
 k=ids[n];f='kplr'+k+'-'+t+'_llc.fits'
 return f,'https://archive.stsci.edu/missions/kepler/lightcurves/'+k[:4]+'/'+k+'/'+f
def cats(n):
 d=candidates(n)
 return [s+'_cat.parquet' for b in ['f158','f062','f106','f184','f146','f087'] for s in d[d.fileSetName.str.endswith(b)].fileSetName.iloc[-2:]]
if __name__=='__main__':
 sources13.fetch(dict(kep(n,t) for n in ids for t in '2009131105131 2009166043257 2009259160929 2009350155506 2010078095331 2010174085026 2010265121752 2010355172524 2011073133259 2011177032512 2011271113734 2012277125453 2012004120508 2012088054726 2012179063303 2013011073258 2013098041711'.split()))
 sources13.fetch({k:base+k for n in ids for k in cats(n)})
def more():
 d=candidates(66)
 return [k+'_cat.parquet' for k in d.fileSetName if k.startswith('r01007') and (k.split('_')[2].endswith('001') or k.endswith('f158') or k.endswith('f106'))]
