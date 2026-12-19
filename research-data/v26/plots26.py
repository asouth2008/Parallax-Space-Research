"""Make the three v26 comparison charts from the shipped full-precision tables."""
from pathlib import Path
import json,numpy as np
root=Path(__file__).parent
assets=root/'figures';src=root/'evidence26';spec=root/'extractions.npz'
if not src.exists():
 assets=root.parent/'cosmos/figures26';src=root.parent/'cosmos/assets/evidence26'
d=json.loads(src.read_bytes());spectra=np.load(spec)
def start(head,sub):
 return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 498" role="img" aria-label="{head}"><rect width="960" height="498" rx="15" fill="#081527"/><g font-family="DejaVu Sans, sans-serif" fill="#e7eff8"><text x="33" y="43" font-size="25" font-weight="bold">{head}</text><text x="33" y="73" font-size="16" fill="#acbfd7">{sub}</text>'
def frame(title,xaxis,xmin,xmax,ymin,ymax,j):
 x0=82+464*j
 x=lambda u:x0+367*(u-xmin)/(xmax-xmin)
 y=lambda v:395-238*(v-ymin)/(ymax-ymin)
 s=f'<text x="{x0}" y="124" font-size="18" fill="#ffd598">{title}</text>'
 for u in np.linspace(xmin,xmax,5):
  s+=f'<path stroke="#25354b" d="M{x(u)} 157V395"/><text font-size="14" x="{x(u)}" y="417" text-anchor="middle">{u:.4g}</text>'
 for v in np.linspace(ymin,ymax,5):
  s+=f'<path stroke="#25354b" d="M{x0} {y(v)}h367"/><text font-size="14" x="{x0-8}" y="{y(v)+5}" text-anchor="end">{v:.3g}</text>'
 s+=f'<text font-size="15" x="{x0+183}" y="448" text-anchor="middle">{xaxis}</text>'
 return x,y,s
def finish(k,s):
 (assets/(k+'.svg')).write_text(s+'<text x="928" y="480" fill="#8fa5c2" font-size="12" text-anchor="end">PARALLAX   /   Aaron South   ·   v26</text></g></svg>')
mint='#68ded2';gold='#fbb66f'
s=start('Cygnus   /   17 paired Roman placements','Vertical axis shows median F184 − F213 in AB magnitudes. Mint marks east and amber marks west.')
for j in range(2):
 x,y,q=frame(['Fewer sources in redder fields','Comparison with the SFD map'][j],['Selected F213 sources per arcmin²','Full-column E(B−V) in mag'][j],*[((0,128), (2,6))[j][0],((0,128), (2,6))[j][1]],-.15,.85,j)
 s+=q
 for r in d['cy']['tests']:
  if r['tag']=='standard':
   t=r[['density','ebv'][j]];color=mint if r['ra']>314 else gold
   s+=f'<circle cx="{x(t):.2f}" cy="{y(r["color"]):.2f}" r="6" fill="{color}" opacity=".88"/>'
finish('dust',s)
s=start('Pegasus W   /   compact F090W catalog matches','F090W AB magnitude increases downward. Area corrections use the two-filter footprint. Some points lie outside the view.')
for j in range(2):
 x,y,q=frame(['Inner 30″   ·   265 matches','30–60″ annulus   ·   81 matches'][j],'F090W − F150W in AB magnitudes',-1,3,30,18,j);s+=q
 for r in d['peg']['pairs']:
  if r['compact'] and (r['r']>=30)==j and -1<r['m']-r['n']<3 and 18<r['m']<30:
   s+=f'<circle cx="{x(r["m"]-r["n"]):.2f}" cy="{y(r["m"]):.2f}" r="3.1" fill="{[mint,gold][j]}" opacity=".82"/>'
finish('diagram',s)
s=start('Webb IFU   /   compare the controls','Vertical axis in µJy. Mint marks the science aperture. Amber marks a sky aperture. Dashed lines show test centers.')
for j,(lo,hi,series,centers) in enumerate([(4.05,4.98,['atlas','nod'],[4.265,4.675]),(8.55,8.66,['pablo','sky0'],[8.586,2.121833*4.064])]):
 u=[spectra[k][(spectra[k][:,0]>lo)&(spectra[k][:,0]<hi)] for k in series]
 a=np.concatenate(u)[:,1];x,y,q=frame(['3I/ATLAS   ·   0.30″','Pablo’s Galaxy   ·   0.34″'][j],'Wavelength in µm',lo,hi,np.nanmin(a),np.nanmax(a),j);s+=q
 for c in centers:s+=f'<path d="M{x(c)} 157V395" stroke="#d7e9fa" stroke-dasharray="4 4"/>'
 for v,col in zip(u,[mint,gold]):
  points=' '.join(f'{x(a):.1f},{y(b):.1f}' for a,b in v if np.isfinite(b))
  s+=f'<polyline fill="none" stroke="{col}" stroke-width="1.65" points="{points}"/>'
finish('spectra',s)
