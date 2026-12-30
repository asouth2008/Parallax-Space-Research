"""Conditional local sheet. Normal illumination flow is an extra assumption."""
import numpy as np,json
from rays32 import geometry,surface,O,dump
def angles(theta,t,days,u,v,D=3400,t0=1680):
 d,z,r=surface(theta,t,D,t0)
 def deriv(i,j,h):
  return (np.array(surface(theta+i*h,t+j*h,D,t0))-surface(theta-i*h,t-j*h,D,t0))/(2*h)
 _,zt,rt=deriv(1,0,1e-7);_,zy,ry=deriv(0,1,.01)
 a,b=np.array([u,v])*365.25/(days*206264.806)
 g=(zt+zy*a/(a*a+b*b))/(rt+ry*a/(a*a+b*b))
 f=(zy-g*ry)/(a*a+b*b)*b/d
 return [g,f,np.rad2deg(np.arctan(np.hypot(g,f)))]
if __name__=='__main__':
 rows=json.load(open(O/'rays.json'))
 for q in rows:
  q['tilts']=[angles(q['theta'],q['t'],q['days'],q['rad'],q['perp'],D,t) for D,t in [(3400,1680),(3100,1680),(3700,1680),(3400,1660),(3400,1700)]]
  print(q['start'],q['end'],q['sd'],np.round(q['tilts'][0],2),np.round(q['geom'],2))
 dump('rays.json',rows)
