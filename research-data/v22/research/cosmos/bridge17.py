from stamps17 import *
def join():
 d=pd.read_csv(R/'cluster_neighbors.csv');p=pd.read_csv(R/'planets.csv')
 q=d[d.clean].copy();q['group']=''
 for h,x,y,k in [(66,.86,2.55,'NE'),(67,-3.23,-1.79,'SW'),(67,-2.32,4.28,'NW')]:
  q.loc[(q.host==f'Kepler-{h}')&(np.hypot(q.east-x,q.north-y)<.18),'group']=k
 q=q[q.group!=''].copy()
 q['radius_pct']=100*(np.sqrt(1+q.ratio)-1)
 g=pd.read_csv(V/'67gaia.csv',dtype={'source_id':str}).set_index('source_id')
 a=g.loc['2128112181565948800'];b=g.loc['2128112250278643840']
 arr=[]
 for epoch in [2009.5,2012.5,2016.,2026.87]:
  x=(b.ra-a.ra)*3600*np.cos(np.radians(a.dec))+(b.pmra-a.pmra)*(epoch-2016)/1000
  y=(b.dec-a.dec)*3600+(b.pmdec-a.pmdec)*(epoch-2016)/1000
  arr.append(dict(epoch=epoch,east=x,north=y,sep=np.hypot(x,y),pa=np.degrees(np.arctan2(x,y))%360))
 print(arr);print(q.groupby(['group','band'])[['sep','pa','dm','radius_pct']].median().round(3))
 print(g[['pmra','pmdec','pmdec_error','parallax','parallax_error','ruwe']].to_string())
 c=p[p.hostname.isin(q.host)].sort_values('hostname')[['hostname','pl_orbper','pl_orbsmax','pl_rade','ra','dec','sy_dist','light_s','st_mass','pl_trandur']]
 return q,pd.DataFrame(arr),c
def viewer():
 q,t,c=join()
 save('cluster_blends',q);save('cluster_relative',t)
 pack('cluster17',dict(images=render(),stars=compact(c),relative=compact(t),neighbors=compact(q[['host','group','band','east','north','sep','pa','dm','ratio','radius_pct']]),**{k:compact(pd.read_csv(R/('cluster_'+k+'.csv'))) for k in ['phase','signal']}))
if __name__=='__main__':viewer()
