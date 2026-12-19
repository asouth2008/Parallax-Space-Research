from reach import *
from bs4 import BeautifulSoup
s=BeautifulSoup(Path('vista/sat.html').read_bytes(),'lxml')
urls=[a['href'] for a in s.select('a[href]') if 'assets.science' in a['href']]
run({'m31.jpg':urls[2],'spectralist.csv':tap('select * from spectra'),'spec_sample.csv':tap('select top 3 * from spectra'),'jpl_saturn.html':'https://science.nasa.gov/saturn/facts/','saturn_ring.png':'https://www.solarsystemscope.com/textures/download/2k_saturn_ring_alpha.png','rawtd.csv':tap('select top 2 * from TD')})
