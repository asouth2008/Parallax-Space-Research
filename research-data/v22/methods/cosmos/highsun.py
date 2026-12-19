from parfetch import *
q={}
for fp in [Path('sol/20261211_121038_1024_HMII.jpg')]+sorted(Path('par').glob('*1024_HMII.jpg')):
 u=fp.with_suffix('.jpg.url').read_text().replace('1024_HMII','4096_HMII')
 q[u.split('/')[-1]]=u
run(q)
