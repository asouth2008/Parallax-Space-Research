exec(open('alignj.py').read().split('tab=[]')[0])
M=np.load('regj.npy')
img=c.imread('jw.jpg',c.IMREAD_REDUCED_COLOR_2)
a=np.load('cut/jets.npz');grid=[]
for row in csv.DictReader(open('jets.csv')):
 if not row['tile']:continue
 p=project(float(row['ra_deg']),float(row['dec_deg']))@M[:,:2].T+M[:,2]
 B=M[:,:2]*(-.055)
 h=c.warpAffine(img,np.c_[B,p[0]-B@[125,125]],(251,251),flags=c.INTER_CUBIC|c.WARP_INVERSE_MAP)
 ims=[h]
 for k in ('f213','f062'):
  x=a[row['MHO']+k][::-1]
  lo,m,s,high=np.nanpercentile(x,[1,50,80,99.8])
  z=np.arcsinh((x-lo)/(s-lo))
  ims.append(c.cvtColor(np.clip(z/np.arcsinh((high-lo)/(s-lo))*255,0,255).astype('uint8'),c.COLOR_GRAY2BGR))
 whole=np.hstack(ims);c.imwrite('record/MHO'+row['MHO']+'.jpg',whole,[c.IMWRITE_JPEG_QUALITY,96]);grid.append(c.resize(whole,(345,115)))
grid.append(np.zeros_like(grid[0]));c.imwrite('grid.jpg',np.vstack([np.hstack(grid[j:j+2]) for j in range(0,len(grid),2)]))
