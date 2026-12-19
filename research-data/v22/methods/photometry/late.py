from fullrank import *
import pandas as pd
z=np.nanmedian(np.lib.stride_tricks.sliding_window_view(r,5,axis=1),2)
rough=np.nanpercentile(abs(r[:,2:-2]-z),90,axis=1)
value=np.nanmax(z[:,58:],1)-np.nanmedian(z[:,:58],1)
metric=value/(rough+.008+scatter)
idx=np.argsort(-metric)
for j in idx[:16]:
 i=ii[j];print(i+1,round(value[j],2),round(dd[i],2),np.round(r[j,::6],2))
pd.DataFrame(dict(target=ii+1,ra_deg=v['ra'][ii,0],dec_deg=v['dec'][ii,0],n=ok[ii].sum(1),score=score,amp_mag=amp,noise_mag=noise,scatter_mag=scatter,late_metric=metric,late_fade_mag=value,OGLE_nearest=np.array(names)[jj[ii]],OGLE_arcsec=dd[ii])).sort_values('score',ascending=False).to_csv('record/full_screen.csv',index=False)
