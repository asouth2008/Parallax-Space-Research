import fetchmotion as f
from pathlib import Path
f.root=Path('flash'); f.root.mkdir(exist_ok=True)
run=f.run
pn='https://raw.githubusercontent.com/PantheonPlusSH0ES/DataRelease/main/Pantheon%2B_Data/'
if __name__=='__main__':
 run({'SN.dat':pn+'4_DISTANCES_AND_COVAR/Pantheon%2BSH0ES.dat','SN.md':pn+'4_DISTANCES_AND_COVAR/README','SNweb.html':'https://esawebb.org/images/SN1987a-1/','SNweb2.html':'https://esawebb.org/images/SN1987a-2/','SN.jpg':'https://cdn.esawebb.org/archives/images/large/SN1987a-1.jpg','HST.html':'https://esahubble.org/images/heic1704b/','hseq.jpg':'https://cdn.esahubble.org/archives/images/large/heic1704b.jpg','minor.api':'https://ssd-api.jpl.nasa.gov/sbdb_query.api?fields=spkid,full_name,a,e,i,om,w,ma,epoch,diameter,H,per,q,ad,albedo&sb-kind=a&sb-cdata=%7B%22AND%22%3A%5B%22diameter%7CGT%7C100%22%5D%7D'})
