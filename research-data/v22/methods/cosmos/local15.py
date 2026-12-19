from ulx15 import *
def sources():
 d={}
 for i,site in enumerate(['vizier.cfa.harvard.edu','vizier.cds.unistra.fr']):
  d[f'ungc{i}.tsv']='https://'+site+'/viz-bin/asu-tsv?-source=J/AJ/145/101&-out.max=9999&-out.all'
 d['readme']='https://cdsarc.cds.unistra.fr/ftp/J/AJ/145/101/ReadMe'
 d['nearby.html']='https://www.sao.ru/lv/lvgdb/introduction.php'
 return d
if __name__=='__main__':fetch(sources())
