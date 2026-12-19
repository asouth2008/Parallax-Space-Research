from get import *
d={s+'.tsv':viz(u,55000) for s,u in dict(cns='J/A+A/670/A19/cns5',oc='J/A+A/640/A1/table1',lg='J/AJ/144/4/catalog',mr='J/ApJS/199/26/table3',high='J/ApJS/259/20/table10').items()}
d['mr.tsv']+='&-out=ID,RAJ2000,DEJ2000,cz,Kcmag'
d['qso.tsv']=viz('VII/289/dr16q',18000)+'&-out=SDSS,RAJ2000,DEJ2000,z&z=1..6'
d['jpl']='https://maps.jpl.nasa.gov/tmaps/'
d['jades.html']='https://jades-survey.github.io/scientists/data.html'
d['jweb']='https://archive.stsci.edu/hlsp/jades'
d['ssc']='https://www.solarsystemscope.com/textures/'
parallel(d)
