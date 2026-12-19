exec(open("align.py").read().split("m,t=")[0])
a=c.imread('oc.png')[1410:2660,470:1840].astype('f')
b=a-c.GaussianBlur(a,(0,0),12)
web=c.imread('jw.jpg').astype('f')
def cent(im,point,r):
 x,y=round(point.real),round(point.imag)
 yy,xx=np.mgrid[y-r:y+r+1,x-r:x+r+1]
 w=im[yy,xx].mean(2);w=np.maximum(w-np.percentile(w,55),0)
 return (w*(xx+1j*yy)).sum()/w.sum()
j=np.array([cent(web,p,11) for p in j])
z=np.array([cent(b,p,5) for p in z])
m,t=np.linalg.lstsq(np.c_[j,j**0],z,rcond=None)[0]
print(j,z,m,t,abs(j*m+t-z))
M=np.array([[m.real,-m.imag,t.real],[m.imag,m.real,t.imag]])
v=c.warpAffine(np.clip(65+5*b,0,255).astype('uint8'),M,(1280,1047),flags=c.WARP_INVERSE_MAP|c.INTER_CUBIC)
c.imwrite("pair2.png",np.hstack((web[95:955],v[95:955])).astype('uint8'))
c.imwrite("tip.png",np.hstack((web[60:340,860:1140],v[60:340,860:1140])).astype('uint8'))
