import cv2,numpy as np,json,base64
from pathlib import Path
for i in range(21):
 im=cv2.imdecode(np.frombuffer(base64.b64decode(json.load(open('assets/stamps'+str(i))).split(',')[1]),np.uint8),0)
 assert im.shape==(101*(24 if i<20 else 13),404),im.shape
print('All 493 stamp rows present')
