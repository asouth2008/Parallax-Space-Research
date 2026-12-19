from oldlight import *
d={}
for label,x,y in [(221,150.06180,2.213634),(111,150.092644,2.215499)]:
 for k in ['cosmos2020c','cosmos2020f','cosmos2015','cosmos_phot','cosmos_ib_phot','cosmos_morph_zurich_1']:
  d['id'+str(label)+k+'.csv']=tap("SELECT * FROM "+k+" WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',"+str(x)+","+str(y)+",0.0008))=1","https://irsa.ipac.caltech.edu/TAP/sync")
fm.run(d)
