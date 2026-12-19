"""Readable tables and a fixed time plot from the pinned record."""
import json,csv
from pathlib import Path
d=Path(__file__).parent
e=json.loads((d/'evidence24').read_text())
with (d/'products.csv').open('w',newline='') as f:
 rows=e['products']
 w=csv.DictWriter(f,fieldnames=['id','field','program','instrument','band','start','end','filedate','created','release','ra','dec','detector','exposure','context','pipeline','obs_id','footprint','parentCreated','target','bytes','sha256','url'])
 w.writeheader();w.writerows(rows)
s=e['series'];q=s['outlier'];track=s['track']
def X(i):return 78+1.79*track[i]['minutes']
def Y(v):return 223-3900*(v-1)
plot=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 420"><rect width="920" height="420" rx="20" fill="#091625"/><g font-family="sans-serif" fill="#dceafa"><text x="48" y="49" font-size="26">A dip on WFI01</text><text x="48" y="81" fill="#a2c4db">Roman F129  /  December 18, 2026  /  Relative PSF flux  /  41 exposures</text>']
for v in (.98,1,1.02):
 plot.append(f'<path d="M77 {Y(v):.1f}H875" stroke="#35506b"/><text x="27" y="{Y(v)+6:.1f}">{v:.2f}</text>')
for k,r in enumerate(track):
 x=X(k);y=Y(q['curve'][k]);c='#ffbc7b' if r['injected'] else '#74e8d7'
 plot.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4.5" fill="{c}"/>')
 if k in (0,11,23,40):
  plot.append(f'<text x="{x:.1f}" y="346" text-anchor="middle">{r["start"][11:16]}</text>')
 if r['id'].split('_')[1] in ('0041','0054','0064'):
  plot.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="9" stroke="#fff" fill="none"/>')
plot.append('<text x="44" y="390" fill="#ffbc7b">UTC  ·  Orange marks the test window. Rings mark detector checks.</text><text x="870" y="390" text-anchor="end">Aaron South  /  Parallax</text></g></svg>')
(d/'figures'/'Pulse.svg').write_text('\n'.join(plot)+'\n')
