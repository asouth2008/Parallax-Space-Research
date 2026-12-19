from pairget import *
from gaiaquery import tap
from binary import *
ids=near.loc[[4001,4000,4625,4626,5217,5218,1119,1121,89,90,4633,4634,954,955,990,991,1624,1625,4176,4177,4201,4202,1053,1052,2197,2198,1723,1724,294,295,2241,2242,3474,3475,5800,5801]+near.index[near.rv_flag].tolist()]
q={t+'.csv':tap('SELECT * FROM gaiadr4.nss_'+t+' WHERE source_id IN ('+','.join(ids.source_id.dropna())+')') for t in ['acceleration_astro','resolved_pair','multiplicity','two_body_orbit','non_linear_spectro','multiple_orbits','masses']}
run(q)
