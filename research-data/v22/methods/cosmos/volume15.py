from measure15 import *
from io import StringIO
def universe():
 s=(V/'ungc0.tsv').read_text().split('#Table')[1];s=s[s.index('recno\tName'):];a=pd.read_csv(StringIO(s),sep='\t',dtype=str,skiprows=[1,2],keep_default_na=False)
 print(len(a),a.columns[:5],a.iloc[-1,:4])
 for k in a:a[k]=a[k].str.strip()
 for k in 'Dist HRV Vlg KLum M26 MHI Ti1 Ti5 A26 vAmp BMag'.split():a[k]=pd.to_numeric(a[k],errors='coerce')
 sky=SkyCoord(a.RAJ2000.to_list(),a.DEJ2000.to_list(),unit=('hourangle','deg'))
 a['ra']=sky.ra.deg;a['dec']=sky.dec.deg
 a['l']=sky.galactic.l.deg;a['b']=sky.galactic.b.deg
 a['x'],a['y'],a['z']=sky.galactic.cartesian.xyz.value*a.Dist.values
 a['look_myr']=3.261564*a.Dist
 xyz=a[['x','y','z']].values
 names={k:i for i,k in enumerate(a.Name)};a['main_id']=[names.get(k,-1) for k in a.MD]
 a['index']=np.arange(len(a));a['main_sep']=np.where(a.main_id>=0,np.linalg.norm(xyz-xyz[a.main_id],axis=1),np.nan)
 a['near_sep'],a['near_id']=[x[:,1] for x in cKDTree(xyz).query(xyz,k=2)]
 a['mass_proxy']=a.vAmp**2*a.A26/2/4.30091e-6
 lv=pd.read_csv(R/'lvdb.csv').dropna(subset=['ra','dec','distance_modulus']).reset_index(drop=True)
 sk=SkyCoord(lv.ra,lv.dec,unit='deg')
 j,d,_=sky.match_to_catalog_sky(sk);l,_,_=sk.match_to_catalog_sky(sky)
 m=(l[j]==np.arange(len(a)))&(d.arcsec<60)
 a['lv_key']=np.where(m,lv.key.values[j],'')
 a['lv_sep']=np.where(m,d.arcsec,np.nan)
 a['lv_mpc']=np.where(m,10**(lv.distance_modulus.values[j]/5-5),np.nan)
 rot=pd.read_csv(R/'rotation.csv');a['curve']=a.Name.isin(rot.name)
 print(a[['main_id','near_id','lv_sep','lv_mpc','curve']].describe());print('curve',a.curve.sum(),'linked',(a.main_id>=0).sum())
 print(a[a.Name.isin(['NGC0300','NGC0055','NGC0628','MESSIER031'])][['Name','Dist','lv_mpc','near_id','near_sep','main_id','main_sep']])
 fields='index Name ra dec l b x y z Dist f_Dist look_myr HRV Vlg KLum M26 MHI l_MHI Ti1 Ti5 A26 vAmp BMag MD main_id main_sep near_id near_sep mass_proxy lv_key lv_sep lv_mpc curve'.split()
 out=a[fields].round(8)
 return out
def scenario(t):
 a=t[t.Name=='NGC0300'].iloc[0];b=t[t.Name=='NGC0055'].iloc[0]
 cossep=(a.x*b.x+a.y*b.y+a.z*b.z)/(a.Dist*b.Dist)
 vals=[]
 for d in [1.86,a.lv_mpc,2.08,2.15]:
  sep=np.sqrt(d*d+b.Dist**2-2*d*b.Dist*cossep)
  vals.append([d,sep,(a.main_sep/sep)**3,3.261564*d,d*4.84814, np.degrees(np.arccos(cossep))])
 return pd.DataFrame(vals,columns='distance separation tidal_ratio look_myr pc_arcsec angle'.split())
if __name__=='__main__':
 a=universe();b=scenario(a);print(b);save('volume',a);save('n300_depth',b);pack('volume15',dict(g=compact(a,6),d=compact(b)))
