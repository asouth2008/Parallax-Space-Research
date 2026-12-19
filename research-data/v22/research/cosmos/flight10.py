from skynodes import *
p=pd.read_csv(R/'planets.csv')
yrpc=3.261563777
p=p[p.sy_dist.gt(0)&p.pl_orbper.gt(0)&p.pl_orbperlim.eq(0)]
v=p[['pl_name','hostname','sy_dist','pl_orbper']].copy()
v['flight_yr']=p.sy_dist*yrpc;v['turns']=v.flight_yr*365.25/p.pl_orbper
v['lower_turns']=yrpc*365.25*(p.sy_dist+p.sy_disterr2)/(p.pl_orbper+p.pl_orbpererr1)
v['upper_turns']=yrpc*365.25*(p.sy_dist+p.sy_disterr1)/(p.pl_orbper+p.pl_orbpererr2)
v.loc[(p.pl_orbper+p.pl_orbpererr2<=0)|(p.sy_dist+p.sy_disterr2<=0),['lower_turns','upper_turns']]=np.nan
v['span']=v.upper_turns-v.lower_turns
print(len(v),v.span.count(),(v.span>=1).sum(),v[v.span<0].shape)
print(v[v.pl_name.isin(['Proxima Cen b','HD 80606 b','TRAPPIST-1 e'])].to_string(index=False))
save('in_flight',v)
q=pd.read_csv(R/'near_motion.csv');t=q[['id','name','host','d']].copy();t['flight_years']=t.d*yrpc;t['double_yr']=2*t.flight_years
save('light_sphere',t)
print([(x,len(t[t.flight_years<=x]),t[t.flight_years<=x].host.count()) for x in [5,10,25,50,75]])
pack('flightRange',compact(v[['pl_name','turns','span']],6))
