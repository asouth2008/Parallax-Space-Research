from stars import *
from grid import get
import pandas as pd
from astropy.coordinates import SkyCoord
cord=SkyCoord(v['ra'][:,0],v['dec'][:,0],unit='deg')
assert (np.arange(len(pos))+1==v['label'][:,0]).all()
print(len(ii),len(ga),len(vs),len(names))
def screen():
 s=pd.DataFrame(dict(target=ii+1,ra_deg=v['ra'][ii,0],dec_deg=v['dec'][ii,0],gal_l_deg=cord.galactic.l.deg[ii],gal_b_deg=cord.galactic.b.deg[ii],nn_arcsec=v['nn_distance'][ii,0],n=ok[ii].sum(1),score=score,amp_mag=amp,noise_mag=noise,scatter_mag=scatter,OGLE_nearest=np.array(names)[jj[ii]],OGLE_arcsec=dd[ii],GaiaVar_nearest=[ga[j][0] for j in gj[ii]],GaiaVar_arcsec=gd[ii],VSX_nearest=[vs[j][3].strip() for j in vj[ii]],VSX_arcsec=vd[ii])).sort_values('score',ascending=False)
 s.to_csv('record/screen.csv',index=False)
 print(s[s.target.isin(np.array(leads[:6])+1)].round(5).to_string(index=False))
screen()
out=[]
for i in leads[:6]+[20185,11968]:
 for j in (0,6,8,15,22,28):
  a=np.load('cut/L%02d.npz'%j)
  im=a['data'][np.where(a['ids']==i)[0][0]]
  y,x=np.indices(im.shape)
  def center(k):return 40+v[k+'_centroid'][i,j]-round(v[k+'_centroid'][i,0])
  d=np.hypot(x-center('x'),y-center('y'));bg=np.nanmedian(im[(d>8)&(d<=12)])
  out.append([i+1,j,v['times'][j],h[j],bg,*[np.sum(im[d<=rad]-bg) for rad in (3,4,5)]])
p=pd.DataFrame(out,columns='target j utc h local_bg sum3 sum4 sum5'.split());p.to_csv('record/pixels.csv',index=False)
print(p.pivot(index='target',columns='j',values='sum4').apply(lambda x:x/x[28],axis=1).round(3))
