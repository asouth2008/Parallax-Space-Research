from flashget import *
import pandas as pd
a=pd.read_csv('records/pantheon_events.csv')
g=pd.read_csv('records/web.csv').set_index('name')
queries={}
for name,t in a[a.sibling.notna()].groupby('candidate'):
 k=t.iloc[0].aliases
 x,y=g.loc[name,['ra','dec']]
 print(k,x,y,flush=True)
 s=f'ra={x}&dec={y}'
 queries[k+'-decals.jpg']=f'https://www.legacysurvey.org/viewer/jpeg-cutout?{s}&layer=ls-dr10&pixscale=0.262&size=600'
 queries[k+'-9.jpg']=f'https://www.legacysurvey.org/viewer/jpeg-cutout?{s}&layer=ls-dr9&pixscale=0.262&size=600'
 queries[k+'-dss.jpg']=f'https://alasky.cds.unistra.fr/hips-image-services/hips2fits?hips=CDS%2FP%2FDSS2%2Fcolor&width=600&height=600&fov=0.044&projection=TAN&coordsys=icrs&{s}&format=jpg'
 queries[k+'-pan.jpg']=f'https://alasky.cds.unistra.fr/hips-image-services/hips2fits?hips=CDS%2FP%2FPanSTARRS%2FDR1%2Fcolor-z-zg-g&width=600&height=600&fov=0.044&projection=TAN&coordsys=icrs&{s}&format=jpg'
run(queries)
