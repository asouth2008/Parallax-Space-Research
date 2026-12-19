from grism11 import *
t=[]
for i,r in q.iterrows():
 for j in [0,2]:
  with fits.open(P/files[3*i+j][1]) as f:
   for a in [3,5]:
    h=f['EXTRACT%dPIX1D'%a].data
    for k in ['','_NOD2']:
     for wd in [.022,.027,.030]:
      val,err,c=integral(h,r.ha_um-wd,r.ha_um+wd,k)
      y,e,_=integral(h,.496029*(1+r.z_Spec)-.021,r.o3_um+.021,k)
      t.append(dict(Unique_ID=r.Unique_ID,edge=r.edge,nod=2 if k else 3,pixels=a,halfwidth=wd,mode='p' if j else 'g',red=val,noise=err,red_snr=val/err,oxygen=y,oxygen_snr=y/e))
u=pd.DataFrame(t).pivot(index=['Unique_ID','edge','pixels','nod','halfwidth'],columns='mode');u.columns=['_'.join(c) for c in u.columns]
u=u.reset_index()
u['minsn']=u[[x for x in u if '_snr_' in x]].min(axis=1,skipna=False)
u['fold']=u.red_p/u.red_g*u.oxygen_g/u.oxygen_p
save('line_robustness',u)
for j in [0,3,5]:
 print(j,u[u.minsn>=j].groupby(['pixels','nod','halfwidth','edge']).fold.agg(['median','size']).unstack().round(2))
print(u.query('pixels==5 & nod==3 & halfwidth==0.027')[['Unique_ID','red_snr_g','red_snr_p','fold','minsn']].round(2).to_string(index=False))
data=json.loads(Path('assets/lineMode').read_text())
data.pop('charts',None)
data['trials']=compact(u[['Unique_ID','pixels','nod','halfwidth','minsn','fold','edge']],6)
data['rows']=compact(pd.read_csv(R/'line_slits.csv'),5)
pack('lineMode',data)
