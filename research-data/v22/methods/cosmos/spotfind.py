import cv2,numpy as np
from pathlib import Path
for f in sorted(Path('sol').glob('*.jpg')):
 a=cv2.imread(str(f),0);p=max(cv2.findContours(np.uint8(a>20),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea);(x,y),(w,h),_=cv2.fitEllipse(p)
 mask=np.uint8(a+0.0<cv2.GaussianBlur(a,(0,0),12)*.62);yy,xx=np.indices(a.shape);mask[(xx-x)**2+(yy-y)**2>(.49*w)**2]=0
 n,_,st,c=cv2.connectedComponentsWithStats(mask)
 print(f.name[6:8],np.round([x,y,w/2,h/2],2),[(int(c[i,0]),int(c[i,1]),st[i,4].item()) for i in np.argsort(-st[:,4])[1:10]])
