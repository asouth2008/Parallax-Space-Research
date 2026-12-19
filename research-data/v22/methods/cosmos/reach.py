import fetchmotion as fm
from pathlib import Path
from urllib.parse import quote_plus
fm.root=Path('vista')
def tap(q):return 'https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query='+quote_plus(q)+'&format=csv'
run=fm.run
if __name__=='__main__':
 d={'dwarfs.csv':'https://raw.githubusercontent.com/apace7/local_volume_database/main/data/comb_all.csv','dwarf_all.csv':'https://raw.githubusercontent.com/apace7/local_volume_database/main/data/dwarf_all.csv','m31.html':'https://science.nasa.gov/missions/hubble/nasas-hubble-provides-birds-eye-view-of-andromeda-galaxys-ecosystem/','transhead.csv':tap('select top 3 * from transitspec'),'transgroups.csv':tap('select pl_name,count(*) as n from transitspec group by pl_name'),'spectra.csv':tap("select * from transitspec where pl_name='WASP-39 b'"),'transrows.csv':tap("select count(*) as n from transitspec"),'ssp.html':'https://www.solarsystemscope.com/textures/','astro.html':'https://ssd.jpl.nasa.gov/planets/phys_par.html'}
 d.update({k+'.jpg':'https://www.solarsystemscope.com/textures/download/2k_'+k+'.jpg' for k in ['earth_clouds','earth_nightmap','earth_specular_map','moon','venus_surface']})
 run(d)
