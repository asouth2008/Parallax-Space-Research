from pathlib import Path
# Reuse WCS and sampling routines verbatim. Begin with three separated images.
src=Path('roots.py').read_text().split('   cand=[]')[0].replace("for method in (['all','pair'] if fam==39 else ['all']):","if fam!=39:continue\n  for method in ['pair']:")
exec(src+'''
   from scipy.optimize import minimize
   ini=pd.read_csv('lens/roots.csv')
   a=ini.query("family==39 and method=='pair' and model==@team")
   Z0=(W.all_world2pix(a[['RA','Dec']].values,0)-center)*pixscale
   i,j=linear_sum_assignment(cdist(P,Z0));Z0=Z0[j]
   def shape(y):return np.sum((y.reshape(-1,2)-P)**2)
   def common(y):return np.diff(eq(y.reshape(-1,2)),axis=0).ravel()
   def apart(y):return np.linalg.norm(y[:2]-y[2:4])-.05
   res=minimize(shape,Z0.ravel(),method='SLSQP',constraints=[dict(type='eq',fun=common),dict(type='ineq',fun=apart)],options={'ftol':1.e-11,'maxiter':500})
   Z=res.x.reshape(-1,2);b=(Z-f*de(Z)).mean(0)
   print(team,res.success,res.message,np.max(abs(common(res.x))),np.sqrt(shape(res.x)/3),np.linalg.norm(Z[0]-Z[1]))
   assert res.success and np.max(abs(common(res.x)))<1e-6
   def phi(z):return (.5*((z-b)**2).sum(1)-f*np.array([integral(z[0],q) for q in z]))*A/f
   dt=phi(Z);dt-=dt.min()
   check=.5*((Z-b)**2).sum(1)-f*bilinear(psi,Z) if team!='cats' else dt*0
   check=(check-check.min())*A/f
   for k,im in enumerate(g.image):
    world=W.all_pix2world([Z[k]/pixscale+center],0)[0]
    out.append([team,im,*world,*(Z[k]-P[k]),np.linalg.norm(P[k]-Z[k]),dt[k],check[k] if team!='cats' else None,np.linalg.det(jac(Z[k])),np.linalg.norm(eq(Z[k])),*b,np.linalg.norm(b-B.mean(0))])
cols='model image RA Dec west north offset_arcsec delay_days potential_days detA residual betaWest betaNorth source_shift'.split()
tab=pd.DataFrame(out,columns=cols);tab.to_csv('lens/refit39.csv',index=False)
print(tab.round(5).to_string(index=False))
''')
