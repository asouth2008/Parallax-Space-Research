from fetch16 import *
def old():
 return {k.split('/')[-1]:mast+k for k in read('n300HST').dataURL if 'drc.fits' in k and ('17520_37' in k or '12450_06' in k or ('16239_83' in k and 'f814w' in k))}
if __name__=='__main__':sources13.fetch(old())
