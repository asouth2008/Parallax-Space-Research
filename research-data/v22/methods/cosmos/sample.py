from astropy.table import Table,vstack
from astroquery.mast import MastMissions
import numpy as np,pandas as pd
m=MastMissions(mission='roman_wfi')
s=Table.read('../photometry/allK.ecsv')
done=set(pd.read_csv('../photometry/record/products.csv').filename)
q=s[['v02' in k and k+'_cat.parquet' not in done for k in s['fileSetName']]]
t=Table.read('../photometry/Hmast.ecsv');u=t[[s.startswith('r01008_p') for s in t['fileSetName']]]
p=m.get_product_list(vstack([q[np.linspace(0,len(q)-1,48).astype(int)],u]))
p.write('Wproducts.ecsv',overwrite=True)
