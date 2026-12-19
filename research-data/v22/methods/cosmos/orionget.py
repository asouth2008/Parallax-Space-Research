from unionfetch import *
from astropy.table import Table
d=Table.read('union/orion.ecsv').to_pandas()
d=d[d.fileSetName.str.contains('_p_')]
ns=d.fileSetName.tolist()
base='https://mast.stsci.edu/search/roman_wfi/api/v0.1/retrieve_product?product_name='
q={n+'_cat.parquet':base+n+'_cat.parquet' for n in ns}
run({k:v for k,v in q.items() if not Path('union',k).is_file()})
