import pyarrow.parquet as pq,glob,numpy as np,csv
def read(file):
 p=pq.read_table(file)
 return {k:p[k].to_numpy() for k in p.column_names}
pos=[(52.34772632,-52.66048352),(52.18578304,-52.67621011)]
cols='label x_centroid y_centroid ra dec kron_abmag kron_abmag_err fwhm is_extended warning_flags image_flags aper04_flux aper04_flux_err'.split()
if __name__=='__main__':
 with open('log/Roman-sources.csv','w') as f:
  w=csv.writer(f);w.writerow(['field','filter','distance_to_seed_arcsec']+cols)
  for i,(ra,de) in enumerate(pos):
   for file in sorted(glob.glob(('B' if i else '')+'f*_cat.parquet')):
    t=read(file)
    d=np.hypot((t['ra']-ra)*np.cos(np.radians(de)),(t['dec']-de))*3600
    print(file,len(d),[(round(float(d[j]),2),round(float(t['kron_abmag'][j]),2),int(t['label'][j]),round(float(t['fwhm'][j]),1)) for j in np.argsort(d)[:5] if d[j]<5])
    for j in np.argsort(d):
     if d[j]<10:w.writerow(['AB'[i],file.split('_')[0][-4:],d[j]]+[t[k][j] for k in cols])
