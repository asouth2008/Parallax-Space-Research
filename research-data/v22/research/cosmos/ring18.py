from rotate18 import *
def sector(d,p,a):
 r,t=geometry(d['east'],d['north'],p['orient_posang'],p['orient_incl'])
 q=aligned(d,a);fields=dict(gas=d['broad_mom0'],co=d['strict_mom0'],speed=d['strict_mom1']-p['orient_vlsr'],dust=q['229_f770w'],warm=q['229_2100w'])
 for j in ['006','230']:
  fields['arom'+j]=q[j+'_f335m']-q[j+'_f300m']*.8
 for i in ['2','5']:
  fields['color'+i]=-2.5*np.log10(q['f062_'+i]/q['f158_'+i])
 rows=[]
 for k in range(3,26,2):
  for j in range(24):
   ok=(r>=k-1)&(r<k+1)&(np.floor((t+np.pi)/np.pi*12)==j)
   rows.append(dict(radius=k,sector=j,theta=-172.5+15*j,**{band:np.nanmedian(x[ok]) for band,x in fields.items()}))
 return pd.DataFrame(rows)
def compare(s):
 out=[]
 for band in ['co','dust','warm','arom006','arom230','color2','color5']:
  for k in [9,11,13,15,'ring']:
   t=s[s.radius.between(9,15)] if k=='ring' else s[s.radius==k]
   m=t.pivot(index='radius',columns='sector',values='gas').values;v=t.pivot(index='radius',columns='sector',values=band).values
   for j in range(24):
    b=np.roll(v,j,axis=1)
    z=[spearmanr(a,e,nan_policy='omit').statistic for a,e in zip(m,b)]
    out.append(dict(band=band,radius=0 if k=='ring' else k,shift=j,rho=np.mean(z)))
 return pd.DataFrame(out)
def lineprofiles(p):
 h=fits.open(V/'co.fits');head=h[0].header;cube=h[0].data.squeeze()
 y,x=np.indices(cube.shape[1:]);u,v=WCS(head).celestial.all_pix2world(x,y,0)
 r,t=geometry((u-ra)*3600*np.cos(np.radians(dec)),(v-dec)*3600,p['orient_posang'],p['orient_incl'])
 vel=((np.arange(len(cube))+1-head['CRPIX3'])*head['CDELT3']+head['CRVAL3'])/1000
 z={}
 for j in range(24):
  ok=(r>=10)&(r<12)&(np.floor((t+np.pi)/np.pi*12)==j)
  z['s'+str(j)]=np.nanmean(cube[:,ok],axis=1)
 return pd.DataFrame(dict(kms=vel,**z))
def core():
 a=arrays();p=param();d=inputs()
 s=sector(d,p,a);b=compare(s);c=pd.concat([solve(d,p,i) for i in [0,-7.5,7.5]])
 return s,b,c,lineprofiles(p)
if __name__=='__main__':
 for n,z in zip(['ring_cells','ring_rotations','ring_velocity','ring_spectra'],core()):save(n,z)
