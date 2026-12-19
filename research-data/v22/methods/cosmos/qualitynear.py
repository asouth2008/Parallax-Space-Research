from gaiaquery import *
run({'nearflag.csv':tap("SELECT TOP 30000 g.source_id, g.unreliable_astrometry, g.ruwe, g.astrometry_origin, g.ref_epoch FROM gaiadr4.gaia_source AS g WHERE g.parallax>100 AND g.parallax_over_error>30")})
