from gaia27 import *
q="""SELECT a.source_id,a.ra,a.dec,a.pmra,a.pmdec,a.parallax,a.parallax_error,a.ruwe,a.phot_g_mean_mag as g,b.r_med_geo as d,b.r_lo_geo as lo,b.r_hi_geo as hi FROM gaia.dr3lite AS a LEFT OUTER JOIN gedr3dist.main AS b ON a.source_id=b.source_id WHERE 1=CONTAINS(POINT('ICRS',a.ra,a.dec),CIRCLE('ICRS',26.64894,49.24524,0.02))"""
if __name__=='__main__':get('raw/ato.csv',tap(q))
