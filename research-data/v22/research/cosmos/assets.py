from get import *
d={k+'.jpg':'https://www.solarsystemscope.com/textures/download/2k_'+k+'.jpg' for k in 'sun mercury venus_atmosphere earth_daymap mars jupiter saturn uranus neptune'.split()}
d.update({'jades.fits':'https://jades.herts.ac.uk/DR4/Combined_DR4_external_v1.2.1.fits','jades.md':'https://jades.herts.ac.uk/DR4/Readme_DR4_catalogues.md','qz.tsv':viz('VII/289/dr16q',100000)+'&-out=SDSS,RAJ2000,DEJ2000,z&z=2.9..7.5','planet':'https://ssd.jpl.nasa.gov/planets/approx_pos.html'})
parallel(d)
