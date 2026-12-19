from locf import *
g=c.imread('shell.png',0)
v=c.warpAffine(g,c.getRotationMatrix2D((1080,790),-np.angle(M,deg=True),.5),(1700,1450),borderValue=110)
c.imwrite('north.png',v[300:1290,550:1610])
print(sky((1080+690)*8,(790+350)*8))
