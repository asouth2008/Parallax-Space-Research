from parfetch import *
from gaiaquery import tap
import pandas as pd
a=pd.read_csv('records/near_motion.csv',dtype={'source_id':str})
ids=','.join(a[a.id.isin([4449,2674,723,1304,5362,3591,5217,5218,2914,5688,2777,2891,2631])].source_id.dropna())
run({'enc.pdf':'https://bailer-jones.www3.mpia.de/stellar_encounters_gdr3/stellar_encounters_gdr3.pdf','near.pdf':'https://arxiv.org/pdf/2612.03619','dr4subset.csv':tap("SELECT source_id,ra,dec,ref_epoch,parallax,parallax_error,pmra,pmdec,radial_velocity,radial_velocity_error,ruwe FROM gaiadr4.gaia_source WHERE source_id IN ("+ids+")"),'dr3subset.csv':tap('SELECT source_id,ra,dec,ref_epoch,parallax,parallax_error,pmra,pmdec,pmra_error,pmdec_error,radial_velocity,radial_velocity_error,ruwe FROM gaiadr3.gaia_source WHERE source_id IN ('+ids+')')})
