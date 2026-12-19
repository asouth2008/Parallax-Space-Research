from getplanet17 import *
def fieldfiles():
 names=[k.replace('cat.parquet','coadd.asdf') for k in more() if '001_292' in k and k.split('_')[-2] in ['f062','f213']]
 names.extend(k.replace('cat.parquet','coadd.asdf') for k in cats(67) if 'f106' in k)
 return {k:base+k for k in names}
if __name__=='__main__':sources13.fetch(fieldfiles())
