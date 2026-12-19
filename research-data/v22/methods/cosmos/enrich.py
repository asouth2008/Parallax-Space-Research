from buildmap import *
z=pd.read_csv('records/disc.csv');a=read('cep')
e=pd.DataFrame(dict(name=a.ID.str.replace('_',' '),ra=N(a['_RA.icrs']),dec=N(a['_DE.icrs']),d=N(a.Dist)/1000,err=N(a.e_Dist)/1000,period=N(a.Period),age=N(a.Age)))
e=e[(e.d>0)&(e.d<35)&(e.err/e.d<.2)&e.ra.notna()]
print(len(e))
write('disc',pd.concat([z.drop(columns=['l','b']),e],ignore_index=True))
