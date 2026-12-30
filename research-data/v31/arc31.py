"""Fixed apertures on a visually selected bent group. Preserve overlap and background sensitivity."""
from fields31 import *
from returns31 import ap
def measure_arc():
 rows=[];gridimages={}
 for b,psf in [('090w',.04),('200w',.07),('444w',.15)]:
  pair=[sw(p,n=330)[0]for p in sorted(R.glob('jw01837*'+b+'.meta'))]
  for beam in [.28,.40]:
   z=np.nanmedian([q-np.nanmedian(q)for q in pair],0);v=smooth(z,np.sqrt(beam**2-psf**2)/(.08*2.35482))
   for tag,x,y in [('A',315,114),('B',332,106),('C',354,95),('D',367,122)]:
    vals=[ap(v,.3,x-330+i,y-330+j) for i,j in [(0,0),(1,0),(0,1),(-1,0),(0,-1)]]
    blank=[ap(v,.3,i,j)for i in range(-200,235,32)for j in range(-295,-90,32)]
    rows.append(dict(tag=tag,band=b,beam=beam,x=x,y=y,ra=34.4-(x-330)*.08/(3600*np.cos(np.deg2rad(-5.2))),dec=-5.2-(y-330)*.08/3600,ap=vals[0],lo=min(vals),hi=max(vals),scatter=mad(blank),coverage=sum(np.isfinite(q[y,x])for q in pair)))
 table('knots.csv',rows)
 for tag in 'ABCD':
  for beam in [.28,.40]:
   r=[q for q in rows if q['tag']==tag and q['beam']==beam];print(tag,beam,[(round(q['ap'],1),round(q['scatter'],1),q['coverage'])for q in r],r[-1]['ap']/r[1]['ap'])
if __name__=='__main__':measure_arc()
