"""Check ensemble-size sensitivity on the same Roman detector samples, no new exposures."""
from pathlib import Path
import pandas as pd
from scipy.spatial import cKDTree
import numpy as np

def test():
    s=pd.read_csv('records/cloud_stars.csv').set_index('id')
    a=pd.read_csv('records/wfi_native.csv')
    out=[]
    for count in [15,20,30,40,50,60,80,100]:
        b=[]
        for band in [184,213]:
            for chip in [10,11]:
                q=a[a.band==band].set_index('id')
                p=q[q.chip==chip].join(q[q.chip==2],rsuffix='_late',how='inner')
                xy=s.loc[p.index,['x','y']].values
                j=cKDTree(xy).query(xy,k=count+1)[1][:,1:]
                g=[]
                for k in ['fixed','center','wide']:
                    r=-2.5*np.log10(p[k+'_late'].values/p[k].values)
                    g.append(r-np.nanmedian(r[j],axis=1))
                b.append(pd.Series(np.median(g,axis=0),index=p.index,name=f'f{band}_{chip}'))
        d=pd.concat(b,axis=1).dropna()
        worst=d.max(axis=1)
        d['controls']=count
        d['rank_bright']=worst.rank(method='min')
        d['pass_bright']=worst<-.1
        d['pass_faint']=d.iloc[:,:4].min(axis=1)>.1
        assert len(d)==239 and d.index[d.pass_bright].to_list()==[452]
        assert d.loc[452,'rank_bright']==1
        out.append(d.reset_index())
    return pd.concat(out,ignore_index=True)

if __name__=='__main__':
    d=test()
    f=Path('vault20/controls.csv')
    if f.exists():
        pd.testing.assert_frame_equal(d,pd.read_csv(f),atol=1e-7,rtol=1e-7)
    else:
        d.to_csv(f,index=False)
    print(d[d.id==452].to_string(index=False))
