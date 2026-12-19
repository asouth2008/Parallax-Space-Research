from scan20 import *
V=Path('vault22');find16.V=V;import scan20
scan20.V=V
pts.update(ngc4993=(197.450374,-23.381495),craba=(83.63308,22.0145),m31n=(10.68471,41.26875),m33n=(23.4621,30.6599),b452=(266.83579749,-28.376672))
with cf.ThreadPoolExecutor(3) as e:
 for n in ['ngc4993','b452','m31n','craba','m33n']:
  for k in ['roman','JWST']:e.submit(request,n,k)
