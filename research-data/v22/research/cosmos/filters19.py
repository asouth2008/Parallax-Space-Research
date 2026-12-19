from survey19 import *
if __name__=='__main__':sources13.fetch({f+'.xml':'https://svo2.cab.inta-csic.es/theory/fps/fps.php?ID=JWST/NIRCam.'+f for f in 'F212N F466N F405N F480M F410M F182M'.split()})
