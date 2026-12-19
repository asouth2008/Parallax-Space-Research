from unionfetch import *
from astropy.table import Table
if __name__=='__main__':
 d=Table.read('union/cosmos.ecsv').to_pandas()
 base='https://mast.stsci.edu/search/roman_wfi/api/v0.1/retrieve_product?product_name='
 q={n+'_cat.parquet':base+n+'_cat.parquet' for n in d.fileSetName if '_p_' in n}
 run({'specpage':'https://cosmos.astro.caltech.edu/page/specz','cw':'https://cosmos2025.iap.fr/catalog.html','mosaic':'https://cosmos2025.iap.fr/nircam.html','sky':'https://cosmos2025.iap.fr/',**q})
