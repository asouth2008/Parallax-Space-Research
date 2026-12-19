from lrank import *
ga=[l.strip().split('\t') for l in open('var.tsv') if l[0].isdigit()]
gd,gj=cKDTree(xy(*np.array([z[-2:] for z in ga],float).T)).query(pos)
leads=[10755,17045,17937,18533,4279,4395,22849,28174]
if __name__=='__main__':
 for i in leads:
  j=np.where(ii==i)[0][0]
  print(i,v['ra'][i,0],v['dec'][i,0],v['label'][i,0],round(gd[i],2),ga[gj[i]][3].strip(),v['nn_distance'][i].min(),np.median(v['psf_flux'][i]),round(np.nanmax(v['ds'][i]),3))
  print(np.round(r[j],2))
 print(len(ga))
vs=[l.rstrip('\n').split('\t') for l in open('vsx.tsv') if l.strip() and l.strip()[0].isdigit()]
vd,vj=cKDTree(xy(*np.array([z[5:7] for z in vs],float).T)).query(pos)
if __name__=='__main__':
 for i in leads:print(i,vd[i],vs[vj[i]][3],vs[vj[i]][7],vs[vj[i]][20])
