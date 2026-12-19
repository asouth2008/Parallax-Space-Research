from ring18 import *
def get(k):return pd.read_csv(R/(k+'.csv'))
def manifest():
 d=[json.loads((V/(k+'.json')).read_text()) for k in names()]+json.loads((V/'roman.json').read_text())
 for k in sorted(list(V.glob('co*.fits'))+[V/'sample.fits']):
  d.append(dict(key=k.name,url=Path(str(k)+'.url').read_text(),digest=hashlib.sha256(k.read_bytes()).hexdigest()))
 return pd.DataFrame(d)
def media():
 a=arrays();d=inputs()
 def rgb(b,g,r):return jpg(np.dstack([stretch(q,99.4) for q in [b,g,r]]))
 def mean(k):return np.nanmean([a[k+'_2'],a[k+'_5']],axis=0)
 def paint(x):
  w=WCS(fits.getheader(V/'co_strict_mom0.fits')).celestial;y,z=np.mgrid[-180:181,-180:181]*.2
  i,j=w.all_world2pix(*world(z,y),0)
  return map_coordinates(x,[j,i],order=1,cval=np.nan)
 v=paint(d['strict_mom1']);g=paint(d['broad_mom0'])
 c=np.clip((v-1930.5277)/85,-1,1)
 clr=np.dstack([190-150*c-35*abs(c),213-94*abs(c),197+65*c-30*abs(c)])
 clr[~np.isfinite(v)]=[27,15,6]
 pics=[rgb(a['230_f150w'],a['229_f770w'],a['229_2100w']),rgb(mean('f062'),mean('f158'),mean('f213')),jpg(np.uint8(clr.clip(0,255))),jpg(cv2.applyColorMap(stretch(g,99.8),cv2.COLORMAP_INFERNO)),jpg(stretch(a['229_f770w'],99.7))]
 pack('ring18',dict(img=pics,cells=compact(get('ring_cells')),rot=compact(get('ring_rotations')),vel=compact(get('ring_velocity')),lines=compact(get('ring_spectra'),4)))
if __name__=='__main__':save('ring_sources',manifest());media()
