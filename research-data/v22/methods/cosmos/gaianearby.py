from gaiaquery import *
run({'near4.csv':tap("SELECT TOP 30000 g.source_id, g.ra, g.dec, g.parallax, g.parallax_error, g.pmra, g.pmdec, g.phot_g_mean_mag, g.bp_rp FROM gaiadr4.gaia_source AS g WHERE g.parallax>100 AND g.parallax_over_error>30"),'gaia_quality':tap("SELECT TOP 1 * FROM gaiadr4.gaia_source")})
