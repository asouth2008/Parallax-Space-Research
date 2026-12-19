from replay14 import *
def table(name):return pd.read_csv(R/(name+'.csv'))
def compare():
 a=table('gas_catalog');m=table('gas_match')
 t=table('spiral_compare')
 d=t.merge(m,on='peak').merge(a,left_on='source_id',right_on='SOURCE_ID')
 rows=[];summary=[]
 for f in [1,1.4]:
  h=d[(d.fwhm==f)&d.valid&(d.sep<=1)&d.sf]
  h=h[(h.next_sep>1)&~h.source_id.duplicated(keep=False)].dropna(subset=['LOGU','surface','MET_SCAL','DEPROJ_R_R25','AV']).copy()
  h['short']=h.inf770w+h.inf1130w
  h['block']=(h.x_x//270)*100+(h.y_x//270)
  h['residual']=0.
  for b in h.block.unique():
   before=h[h.block!=b];test=h[h.block==b]
   p=np.polyfit(before.LOGU,np.log10(before.inR),1)
   h.loc[test.index,'residual']=np.log10(test.inR)-np.polyval(p,test.LOGU)
  rows.append(h['peak source_id fwhm sep LOGU surface MET_SCAL AV block inR fold short inf2100w residual'.split()])
  def partial(X):
   a=rankdata(X,axis=0)
   B=np.c_[np.ones(len(a)),a[:,2:]]
   c=a[:,:2]-B@np.linalg.lstsq(B,a[:,:2],rcond=None)[0]
   return np.corrcoef(c.T)[0,1]
  groups=[np.flatnonzero(h.block==b) for b in h.block.unique()]
  rng=np.random.default_rng(133)
  draws=[np.concatenate([groups[j] for j in rng.integers(len(groups),size=len(groups))]) for i in range(1000)]
  for field in ['inR','fold','short','inf2100w']:
   for controls in ['','surface MET_SCAL AV DEPROJ_R_R25']:
    X=h[['LOGU',field]+controls.split()].to_numpy()
    lo,hi=np.quantile([partial(X[j]) for j in draws],[.025,.975])
    low=h[h.LOGU<=h.LOGU.quantile(.25)][field].median()
    high=h[h.LOGU>=h.LOGU.quantile(.75)][field].median()
    summary.append([f,field,controls or 'none',len(h),len(groups),partial(X),lo,hi,low,high])
 z=pd.DataFrame(summary,columns='fwhm field controls n blocks rho lo hi low_U high_U'.split())
 x=pd.concat(rows);print(z.round(3).to_string(index=False))
 print(x.loc[x.residual.abs().groupby(x.fwhm).nlargest(3).index.get_level_values(1)].iloc[:6].round(3).to_string(index=False))
 return dict(nebula_test=z,nebula_peaks=x)
def visual():
 a=table('gas_catalog')
 k='REGION_ID x y RAJ2000 DECJ2000 HA6562_VEL HA6562_VEL_ERR logL LOGU MET_SCAL AV HA6562_FLUX HB4861_FLUX OIII5006_FLUX NII6583_FLUX SII6716_FLUX SII6730_FLUX sf sn_sep NII6583_VEL OIII5006_VEL HA6562_SIGMA local_v radius12 deltaN'.split()
 db={g:compact(a[(a.GAL_NAME==g)&a.clean][k],6) for g in ['NGC0628','NGC1433']}
 db['links']=compact(table('gas_match'));db['test']=compact(table('nebula_test'));db['dots']=compact(table('nebula_peaks'))
 pack('gas14',db)
 t=table('sn_inputs')
 snaps=[]
 for i in range(18):
  b=np.load(P/('thumb%d.npy'%i))
  bg=np.nanmedian(b[:10]);z=np.arcsinh(np.nan_to_num(b-bg).clip(0,30)/.4)/np.arcsinh(75)
  img=cv2.applyColorMap(np.uint8(255*z),cv2.COLORMAP_INFERNO)
  img[~np.isfinite(b)]=[39,26,15]
  snaps.append(jpg(img))
 b=np.load(P/'before.npy');l,h=np.percentile(b,[1,99.9]);snaps.append(jpg(np.uint8(255*((b-l)/(h-l)).clip(0,1))))
 pack('rise14',dict(snap=snaps,summary=compact(table('sn_summary')),wings=compact(table('sn_wings')),inputs=compact(t[['utc','frame','exposure','visit','band']])))
if __name__=='__main__':
 for k,v in compare().items():save(k,v)
 visual()
