from fields31 import *
import warnings
warnings.filterwarnings("ignore")
pics={}
for p in sorted(R.glob('jw*.meta')):
 key=p.stem[2:12]+p.stem.split('f')[-1]
 n,step=(500,.089)if '7345'in key or '9371'in key else (350,.025) if '9637'in key else(310,.048)if '12537'in key else(330,.095)
 v,w=sw(p,n=n,step=step);print(key,np.isfinite(v).mean());pics[key]=v
grid(pics,'webb33.jpg',315,4)
grid({p.stem[4:8]+p.stem[21:25]+p.stem[-4:]:cal(p.stem,420,False)for p in sorted(R.glob('r*.npz'))},'rom33.jpg',255,3)
