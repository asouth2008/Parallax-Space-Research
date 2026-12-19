from unionfetch import *
from astropy.table import Table
from gaiaquery import tap
q={}
for key in ['orion','cosmos']:
 for n in Table.read('union/'+key+'.ecsv')['fileSetName']:
  if '_p_' in n and not Path('union',n+'_cat.parquet').exists():
   k=n+'_cat.parquet';q[k]='https://mast.stsci.edu/search/roman_wfi/api/v0.1/retrieve_product?product_name='+k
for name,a,b,r in [('trapez',83.813,-5.399,.135),('cliffgaia',159.22,-58.63,.115),('lmc',80.4,-69.58,.104)]:
 q[name+'.csv']=tap("""SELECT source_id,ra,dec,pmra,pmdec,pmra_error,pmdec_error,parallax,parallax_error,ruwe,phot_g_mean_mag,bp_rp,radial_velocity,radial_velocity_error FROM gaiadr3.gaia_source WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',%s,%s,%s)) AND parallax IS NOT NULL"""%(a,b,r))
print(list(q),flush=True);run(q)
