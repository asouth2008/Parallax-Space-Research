from pathlib import Path
import fetchmotion as fm
import re
fm.root=Path('par');fm.root.mkdir(exist_ok=True)
run=fm.run
if __name__=='__main__':
 q={}
 for typ in ['DSS1','DSS2-red','DSS2-blue','DSS2-infrared']:
  q[typ+'.fits']=f'https://archive.eso.org/dss/dss/image?ra=269.455&dec=4.646&x=17&y=17&mime-type=application/x-fits&Sky-Survey={typ}'
 for n,kind in enumerate(['poss1_red','poss2ukstu_red','poss2ukstu_blue']):
  q['st%d.fits'%n]=f'https://archive.stsci.edu/cgi-bin/dss_search?v={kind}&r=269.455&d=4.646&e=J2000&h=17&w=17&f=fits&c=none&fov=NONE'
 q['day12']='https://sdo.gsfc.nasa.gov/assets/img/browse/2026/12/12/'
 run(q)
