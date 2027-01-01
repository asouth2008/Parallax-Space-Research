from fields31 import *
from PIL import Image
# Compact scientific derivatives for the embedded viewer. Measurements always use calibrated arrays.
def compact():
 for name,n,q in [('opt',330,70),('change',300,56),('dust',330,77)]:
  p=O/'figures'/(name+'.webp');v=Image.open(p).convert('RGB').resize((n,n),Image.Resampling.LANCZOS)
  v.save(p,method=6,quality=q)
if __name__=='__main__':compact()
