"""Render two publication figures and the small table of quantitative results."""
from pathlib import Path
import json,csv
d=Path(__file__).parent;v=json.loads((d/'evidence25').read_text())
fig=d/'figures'
def sheet(name,title,subtitle,series,points=False):
 svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 500"><rect width="980" height="500" rx="18" fill="#081427"/><g font-family="sans-serif" fill="#dfebfa"><text x="36" y="45" font-size="26">'+title+'</text><text x="36" y="77" fill="#acc3dc">'+subtitle+'</text>']
 for i,(lab,xy,mark) in enumerate(series):
  x,y=zip(*xy);L=60+(i%2)*470;T=119+(i//2)*177
  X=lambda a:L+364*(a-min(x))/(max(x)-min(x))
  low,high=(-2.7,2.7) if points else (min(y),max(y))
  Y=lambda a:T+98-94*(a-low)/(high-low)
  svg.append(f'<text x="{L}" y="{T-6}">{lab}</text>')
  for t in [low,high,(high+low)/2]:
   svg.append(f'<path d="M{L} {Y(t):.1f}h364" stroke="#30435c"/><text font-size="12" x="{L-5}" y="{Y(t)+4:.1f}" text-anchor="end">{t:.1f}</text>')
  if mark:svg.append(f'<path d="M{X(mark):.1f} {T}v100" stroke="#ffbf75" stroke-dasharray="4 3"/>')
  if not points:svg.append('<polyline fill="none" stroke="#81dacc" stroke-width="2.4" points="'+' '.join(f'{X(a):.1f},{Y(b):.1f}' for a,b in xy)+'"/>')
  for a,b in xy:svg.append(f'<circle cx="{X(a):.1f}" cy="{Y(b):.1f}" r="3" fill="#93e9d9"/>')
  svg.append(f'<text x="{L}" y="{T+121}" font-size="14">{min(x):.3f}</text><text x="{L+364}" y="{T+121}" font-size="14" text-anchor="end">{max(x):.3f}</text>')
 svg.append('<text x="36" y="474" fill="#acc3dc">Parallax · Aaron South · Data via MAST</text></g></svg>')
 (fig/name).write_text('\n'.join(svg)+'\n')
sheet('detectors.svg','One sky position on three Roman detectors','Relative PSF flux (%) versus elapsed minutes per sequence. Gaps are unsampled.',[(name,[(r['t'],100*(r['rel']-1))for r in v['pulse']['curves'] if r['obs'].endswith(k)],None) for name,k in [('Dec 18 · WFI01 / F129','wfi01_f129'),('Dec 4 · WFI05 / F158','wfi05_f158'),('Dec 4 · WFI05 / F184','wfi05_f184'),('Dec 5 · WFI08 / F184','wfi08_f184')]],True)
g=v['lines'][2]['lines']
sheet('lines.svg','Four line checks in Skyfire 533583','Flux density (µJy) versus wavelength (µm). Gold marks the expectation from the strong oxygen line.',[(name,[row[:2] for row in g[k]['samples']],g[k]['pred'])for name,k in [('[O III] 5008 · anchor','O3'),('[O III] 4960','Oweak'),('Hydrogen beta','Hb'),('Hydrogen alpha','Ha')]])
with (d/'photometry.csv').open('w',newline='') as h:
 c=csv.writer(h,lineterminator='\n')
 c.writerow(['fieldBand','pair','radius_as','delta_nJy','control_mad_nJy','control_median_nJy','n','at_least_as_extreme','alt_sky_nJy','smoothed_nJy','ring_n','ring_mad_nJy'])
 for name,study in v['roman']['tests'].items():
  for r in study['contrasts']:
   for t in r['tests']:c.writerow([name,r['pair']]+[t[k]for k in ['radius','delta','noise','med','n','rank','altSky','smooth','ringN','ringMAD']])
