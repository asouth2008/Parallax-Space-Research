from pairget import *
from gaiaquery import tap
from binary import *
ids=near.loc[[4001,4000,4625,4626,5217,5218,1119,1121,89,90,4633,4634,954,955,990,991,1624,1625,4176,4177,4201,4202,1053,1052,2197,2198,1723,1724,294,295,2241,2242,3474,3475,5800,5801]+near.index[near.rv_flag].tolist()]
q={'jdso.pdf':'https://www.jdso.org/volume16/number3/June_2020_Issue.pdf','recent.pdf':'https://arxiv.org/pdf/2610.31006','ephem':'https://www.astro.gsu.edu/wds/orb6/orb6ephem.txt'}
for dr in (3,4):
 q[f'gaia{dr}.csv']=tap('SELECT source_id,ra,dec,ra_error,dec_error,parallax,parallax_error,pmra,pmra_error,pmdec,pmdec_error,radial_velocity,radial_velocity_error,ruwe,ref_epoch,phot_g_mean_mag FROM gaiadr%d.gaia_source WHERE source_id IN ('%dr+','.join(ids.source_id.dropna())+')')
run(q)
