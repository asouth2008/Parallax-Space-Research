from gaiaquery import *
base=' FROM gaiadr4.gaia_exoplanet_candidates AS c JOIN gaiadr4.'
req={'dr4stars.csv':tap('SELECT TOP 20000 c.gaia_candidate_id, g.source_id, g.ra, g.dec, g.parallax, g.parallax_error, g.pmra, g.pmdec, g.phot_g_mean_mag, g.bp_rp'+base+'gaia_source AS g ON g.source_id=c.source_id')}
for k in ['nss_masses','nss_two_body_orbit_supp','nss_multiple_orbits','nss_two_body_orbit']:
 req[k+'.csv']=tap('SELECT TOP 25000 c.gaia_candidate_id, n.*'+base+k+' AS n ON n.source_id=c.source_id')
for n in ['1999','2024']:
 s=BeautifulSoup((root/(n+'page')).read_bytes(),'html.parser');urls=[a['href'] for a in s.select('a[href]') if 'assets.science' in a['href']]
 req[n+'.jpg']=urls[2]
 if n=='2024':req['full.jpg']=urls[3]
run(req)
