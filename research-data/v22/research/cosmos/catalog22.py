import sources13
from pathlib import Path
V=Path('vault22');sources13.V=V
files={'frbs.csv':'https://raw.githubusercontent.com/FRBs/FRB/main/frb/data/FRBs/FRBs.csv','frbs.json':'https://api.github.com/repos/FRBs/FRB/contents/frb/data/FRBs','frbtab':'https://raw.githubusercontent.com/FRBs/FRB/main/frb/data/FRBs/FRBs.tsv','merger.json':'https://gwosc.org/eventapi/json/GWTC-1-confident/GW150914/v3/','merger2.json':'https://gwosc.org/eventapi/json/GWTC-2.1-confident/GW150914/v4/','burst.json':'https://gwosc.org/eventapi/json/GWTC-2.1-confident/GW170817/v3/'}
if __name__=='__main__':sources13.fetch(files)
