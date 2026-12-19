from gaiaquery import *
q="gaiadr4.gaia_exoplanet_candidates"
run({'dr4count.csv':tap('SELECT count(*) as n FROM '+q),'dr4all.csv':tap('SELECT TOP 30000 * FROM '+q),'dr4head.csv':tap('SELECT TOP 3 * FROM '+q),'dr4HR.csv':tap("SELECT * FROM gaiadr4.nss_two_body_orbit WHERE source_id=2832463659640297472"),**{str(y)+'page':'https://science.nasa.gov/asset/hubble/crab-nebula-'+str(y)+'/' for y in (1999,2024)}})
