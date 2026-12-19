"""Roman WFI repeatability control. Run from the input directory."""
import json
from pathlib import Path
import hashlib
import numpy as np
from scipy.spatial import cKDTree
import pyarrow.parquet as pq

def compare():
    source=[]
    positions=[]
    tables=[]
    for k in range(1,5):
        p=Path('raw')/f'r0100801001001001001_000{k}_wfi01_f213_cat.parquet'
        f=pq.ParquetFile(p)
        m=f.metadata.metadata
        keys=('exposure.start_time','exposure.end_time','exposure.effective_exposure_time',
              'file_date','ref_file.crds.context','image.file_date')
        meta={a:m[('roman.meta.'+a).encode()].decode() for a in keys}
        source.append(dict(meta,id=p.name,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),
            pipeline=m[b'source_catalog.versions.romancal'].decode(),n=f.metadata.num_rows))
        cols='label ra dec psf_flux psf_flux_err aper02_flux aper04_flux nn_distance warning_flags image_flags image_flags2 psf_flags is_extended'.split()
        df=f.read(columns=cols).to_pandas()
        xy=np.array([(df.ra-80.15)*np.cos(np.radians(-69.11)),df.dec+69.11]).T*3600
        positions.append(xy)
        tables.append(df)
    base=cKDTree(positions[0])
    n=len(positions[0])
    good=np.ones(n,bool)
    gaps=[]
    for k,xy in enumerate(positions):
        d,idx=cKDTree(xy).query(positions[0])
        good&=(d<.09)&(base.query(xy[idx])[1]==np.arange(n))
        gaps.append(d)
        tables[k]=tables[k].iloc[idx]
    matched=good.sum()
    def col(key):
        return np.vstack([df[key].to_numpy(float) for df in tables]).T
    for flag in ('warning_flags','image_flags','image_flags2','psf_flags','is_extended'):
        good&=(col(flag)==0).all(1)
    flux=col('psf_flux')
    snr=flux/col('psf_flux_err')
    good&=(np.isfinite(snr)&(snr>=30)).all(1)
    for field in ('aper02_flux','aper04_flux'):
        good&=(col(field)>0).all(1)
    sep=col('nn_distance').min(axis=1)
    rows=[]
    score=np.median(snr,axis=1)
    # Preserve normalized, derived light curves for independent control tests.
    import csv
    keys=('psf_flux','aper02_flux','aper04_flux')
    with open('relative23.csv','w',newline='') as h:
        w=csv.writer(h)
        w.writerow(['first_label','min_sep_as','median_snr']+[f'{k}_rel{i+1}' for k in keys for i in range(4)])
        series=[col(k)[good] for k in keys]
        rel=np.column_stack([x/np.median(x,axis=1)[:,None] for x in series])
        for label,dist,s,x in zip(col('label')[good,0],sep[good],score[good],rel):
            w.writerow([int(label),round(dist,6),round(s,4),*[round(v,7) for v in x]])
    for lo,hi in [(30,100),(100,np.inf)]:
        for cut in ('near','isolated','all'):
            group=(sep<.65 if cut=='near' else sep>1.2 if cut=='isolated' else sep>=0)
            subset=good&group&(score>=lo)&(score<hi)
            for key in ('psf_flux','aper02_flux','aper04_flux'):
                a=col(key)[subset]
                label=col('label')[subset,0].astype(int)
                diff=np.zeros_like(a)
                for split in (0,1):
                    train=label%2==split
                    factor=np.median(a[train]/np.median(a[train],axis=1)[:,None],axis=0)
                    x=a[~train]/factor
                    for j in range(4):
                        diff[~train,j]=100*(x[:,j]/np.median(np.delete(x,j,axis=1),axis=1)-1)
                v=diff[:,-1]
                rows.append(dict(n=len(v),sn=lo,neighbors=cut,method=key,
                    median=np.median(v),mad=1.4826*np.median(np.abs(v-np.median(v))),
                    q95=np.percentile(np.abs(v),95),below=int((v<=-5).sum()),
                    above=int((v>=5).sum()),deep=int((v<=-14).sum()),
                    rotate=[int((a<=-5).sum()) for a in diff.T]))
    # Standardize near and isolated rates to the same S/N distribution.
    bins=[]
    for lo in range(30,100,5):
        rec=dict(lo=lo)
        for name,cut in [('near',sep<.65),('isolated',sep>1.2)]:
            subset=good&cut&(score>=lo)&(score<lo+5)
            rec[name]=int(subset.sum())
            for field in ('psf_flux','aper02_flux','aper04_flux'):
                x=col(field)[subset]
                # Unscaled final/earlier median for an independent check.
                rec[name+field]=int((x[:,-1] <= .95*np.median(x[:,:3],axis=1)).sum())
        bins.append(rec)
    return dict(bins=bins,catalogs=source,matched=int(matched),clean=int(good.sum()),
                offset95=np.percentile(np.array(gaps)[1:,good],95),rows=rows)

if __name__=='__main__':
    Path('roman23.json').write_text(json.dumps(compare(),indent=2,allow_nan=False)+'\n')
