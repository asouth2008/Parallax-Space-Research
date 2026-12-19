import pandas as pd,numpy as np,cv2 as cv
a=pd.read_csv('records/JADES.csv').set_index('Unique_ID')
d=pd.read_csv('records/pairs.csv')
G=[]
for x,y in zip(d.ID1,d.ID2):
 b={x,y}
 for a0 in G.copy():
  if a0&b:b|=a0;G.remove(a0)
 G.append(b)
im=cv.imread('raw/webb.jpg',cv.IMREAD_REDUCED_COLOR_2)
for i,t in enumerate(sorted(G,key=len,reverse=True)):
 r=a.loc[sorted(t)];print(i,len(t),r.NIRCam_DR5_ID.nunique(),r.z_Spec.min(),r.z_Spec.max(),r['x'].max()-r['x'].min())
 x,y=int((r.x.min()+r.x.max())*.5),int((r.y.min()+r.y.max())*.5)
 size=max(110,int(np.ptp(r.x)/2+50),int(np.ptp(r.y)/2+50))
 x,y=np.maximum([size,size],np.minimum([x,y],[im.shape[1]-size,im.shape[0]-size]))
 z=im[y-size:y+size,x-size:x+size].copy()
 for j,(_,s) in enumerate(r.iterrows()):
  u,v=round(s.x-x+size),round(s.y-y+size)
  cv.circle(z,(u,v),10,(110,245,244),1,cv.LINE_AA);cv.putText(z,str(j+1),(u+9,v-9),0,.45,(255,255,255),1,cv.LINE_AA)
 cv.imwrite('records/g%02d.jpg'%i,z,[cv.IMWRITE_JPEG_QUALITY,95])
 if i<4:print(r[['NIRCam_DR5_ID','RA_TARG','Dec_TARG','z_Spec','R3','O3_5007_4','HBaB_4861_4','Ne3_3869_4']].to_string())
