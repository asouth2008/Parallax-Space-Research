from find16 import *
import find16,concurrent.futures as cf
V=Path('vault18');V.mkdir(exist_ok=True);find16.V=V;sources13.V=V
pts.update(cosmos=(150.1205,2.249),sn87=(83.86675,-69.26974),ngc346=(14.7709,-72.177),w2=(156.00,-57.75),m31=(10.68471,41.2688),m33=(23.4621,30.6599),ngc6822=(296.24,-14.8),rubin=(53.13,-27.8),smc=(13.16,-72.8),tar=(84.677,-69.1),cold=(293.9815378,46.687728),south=(54.274,-27.195),sgr=(266.417,-29.007),scl=(15.039,-33.709),sgrb=(266.84,-28.38),gal=(80.894,-69.756))
if __name__=='__main__':
 with cf.ThreadPoolExecutor(4) as p:list(p.map(lambda n:scan([n]),sys.argv[1:] or list(pts)[6:]))
