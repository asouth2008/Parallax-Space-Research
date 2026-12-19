from colors15 import *
def queries():
 return {f'mid{i}.tsv':'https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source='+s+'&-c=13.77025%20-37.695472&-c.rm=6&-out.max=40000&-out.all' for i,s in enumerate(['J/ApJS/219/42/psc','J/ApJ/715/1094/mircat','J/A+A/709/A218/tablea2'])}
if __name__=='__main__':fetch(queries())
