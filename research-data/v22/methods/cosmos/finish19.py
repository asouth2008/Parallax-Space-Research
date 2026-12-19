from skynodes import *
def closeups():
 s=pd.read_csv(R/'cloud_native.csv');q=s[s.layer.str.len()==5].copy();q['filter']=q.layer.str[1:4]
 d=q.groupby(['id','filter']).delta_mag.agg(['median','min','max','count']).reset_index()
 d['percent']=100*(10**(-.4*d['median'])-1)
 save('cloud_change',d)
 a=json.load(open('assets/cloud19'));a['native']=compact(d,5);a['detail']={}
 z=np.load('vault19/native.npz')
 ori=json.load(open('vault19/orientation.txt'));pos=pd.read_csv(R/'native_positions.csv')
 for id in [174,309,688]:
  for f in ['b212','b480']:
   ims=[]
   for v in ['','a','b']:
    r=pos[(pos.id==id)&(pos.layer==f+v)].iloc[0]
    y,x=np.mgrid[-70:70,-70:70]*.005
    dx,dy=np.einsum('ij,jkl->ikl',np.array(ori[f+v]),[x,y])
    plane=z[f+v+'_'+str(id)]
    ims.append(map_coordinates(plane,[dy+r.halfsize+r.y-round(r.y),dx+r.halfsize+r.x-round(r.x)],order=1))
   hi=np.nanpercentile(ims,99.8);lo=np.nanpercentile(ims,8)
   for i,v in zip(ims,['','a','b']):
    b=np.uint8(255*np.arcsinh(np.nan_to_num((i-lo)/(hi-lo)).clip(0,1)*12)/np.arcsinh(12))
    a['detail'][f+v+'_'+str(id)]=jpg(cv2.resize(b,(140,140),interpolation=cv2.INTER_CUBIC))
 pack('cloud19',a);print(d[d.id.isin([174,309,688])])
if __name__=='__main__':closeups()
