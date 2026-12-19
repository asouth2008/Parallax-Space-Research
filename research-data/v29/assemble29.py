from disk29 import *
def run():
 d={k:json.load(open(out/(k+'.json'))) for k in ['clock','alias','disk','gravity','picture']}
 d['sky']=[]
 for i,(name,z,x,y,D) in enumerate([('M51 · central field',4,202.469,47.195,8400000),('NGC 604 · aperture',3,23.64,30.785,809000)]):
  a=SkyCoord(x,y,unit='deg').galactic
  d['sky'].append(dict(name=name,zone=z,ra=x,dec=y,seconds=D*102927125.,pc=D,source='fields29',idx=i,l=a.l.deg,b=a.b.deg))
 d['links']=[dict(host=h,prefix=p,claim=a,measurement=b,method=c,check=t) for h,p,a,b,c,t in [
 ('tour:17','-','NE receding relative to center','rotation29','disk29.py','NW near from PHAT, optical geometry test inconclusive'),
 ('tour:17','-','Inner force does not fix exterior','neighbors29','mass29.py','Distance-resolved outer velocities'),
 ('volume:727','m','Color tracks 7.7 micron lanes','lanes29','image29.py','Reobserve with matched PSFs'),
 ('group:52','n','Cavity and rim occupy different projected scales','products29','image29.py','Map ionized gas with spectroscopy')]]
 dump('evidence29',d)
if __name__=='__main__':run()
