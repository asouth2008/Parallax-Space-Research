from scan17 import *
from fetch16 import base
def files():
 return {k+'_cal.asdf':base+k+'_cal.asdf' for k in read('barroman').fileSetName if 'wfi16' in k and ('0002_wfi' in k or '0003_wfi' in k) and ('146' not in k)}
if __name__=='__main__':sources13.V=V;sources13.fetch(files())
