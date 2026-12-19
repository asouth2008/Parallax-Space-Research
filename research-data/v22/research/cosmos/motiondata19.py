from survey19 import *
def catalogs():
 return {n+'.tsv':'https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source='+k+'&-out.all&-out.max=50000' for n,k in [('sch','J/A%2BA/502/91'),('fritz','J/ApJ/821/44'),('ghez','J/ApJ/837/34')]}
if __name__=='__main__':sources13.fetch(catalogs())
