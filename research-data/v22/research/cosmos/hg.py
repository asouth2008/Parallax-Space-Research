from binary import *
src=Path('pair/hg.tsv')
if src.exists():
 hg=pd.read_csv(src,sep='\t',comment='#',dtype=str,skip_blank_lines=True).iloc[2:]
 hg['Gaia']=hg.Gaia.str.strip()
 hg=hg[hg.Gaia.isin(near.source_id.dropna())].copy()
 hg.to_csv('pair/nearHG.csv',index=False)
hg=pd.read_csv('pair/nearHG.csv',dtype={'Gaia':str})
g=near.reset_index().merge(hg,left_on='source_id',right_on='Gaia',suffixes=('_cns',''))
g['offset']=SkyCoord(g.ra+(g.EpochRAgaia-2016)*g.pmRA/3.6e6/np.cos(np.radians(g.dec)),g.dec+(g.EpochDEgaia-2016)*g.pmDE/3.6e6,unit='deg').separation(SkyCoord(g.RA_ICRS,g.DE_ICRS,unit='deg')).mas
g['valid']=(g.offset<10+.051*np.hypot(g.pmRA,g.pmDE))&(g.epoch==2016)&((g.HIP==g.hip)|(g.hip==0))
g['east']=g.pmRA-g.pmRAhg;g['north']=g.pmDE-g.pmDEhg
g['speed_ms']=4.74047*g.d*np.hypot(g.east,g.north)
g['xrate']=2*g.east/(g.EpochRAgaia-g.EpochRAhip)
g['yrate']=2*g.north/(g.EpochDEgaia-g.EpochDEhip)
g['accel_msyr']=4.74047*g.d*np.hypot(g.xrate,g.yrate)
g['suspect']=g.chi2>=11.8
cols='id HIP Gaia valid offset chi2 pmRA pmDE pmRAhg pmDEhg east north speed_ms xrate yrate accel_msyr suspect'.split()
save('accel',g[cols])
if __name__=='__main__':
 print(len(hg),len(g),g.valid.sum(),g[g.valid].suspect.sum(),sum(g.valid&g.rv_flag),g.valid.sum()-g[g.valid].id.nunique())
 print(g[(g.id.isin([4001,4000,5217,5218,4449,1119,1121,4633,4634,89,90])|g.rv_flag)][['id','gj','HIP','valid','chi2','east','north','speed_ms','accel_msyr','dpmRA','dpmDE']].round(4).to_string(index=False))
 print(g[g.valid&g.host.notna()].nlargest(10,'chi2')[['id','gj','host','chi2','speed_ms']].round(2).to_string(index=False))
