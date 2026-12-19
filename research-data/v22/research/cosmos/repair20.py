from center20 import *
k='jw10678-o078_t078_nircam_clear-f212n'
def repair():
 start=21859200;count=29377920
 def block(i):
  u=min(2000000,count-i);return ch.chunk(k,start+i,u)
 with cf.ThreadPoolExecutor(5) as e:
  data=b''.join(e.map(block,range(0,count,2000000)))
 assert len(data)==count
 (V/(k+'_'+str(start)+'_'+str(count)+'.bin')).write_bytes(data)
 get('arches',k)
if not (V/(k+'.npy')).exists():repair()
