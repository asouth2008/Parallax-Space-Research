from getplanet17 import *
def sources():
 u='https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/AJ/153/71,J/ApJ/783/4&-out.all&KOI='
 return {str(k)+'uk.tsv':u+str(k) for k in [2115,1958]}
if __name__=='__main__':sources13.fetch(sources())
def lookup():
 p=(V/'2115uk.tsv').read_text().splitlines()
 head=next(l.split('\t') for l in p if l.startswith('recno\tKOI\tm_KOI\tNobs'))
 line=next(l.split('\t') for l in p if l.strip().startswith('784\t2115\tB'))
 r=dict(zip(head,line))
 d={k:float(r[k]) for k in ['Sep','e_Sep','PA','e_PA','DJmag','e_DJmag','DLP600','e_DLP600']}
 a=pd.read_csv('records/cluster_relative.csv');t=a[a.epoch==2012.5].iloc[0]
 return pd.DataFrame([dict(host='Kepler-67',koi='2115 B',reference='J/AJ/153/71/table8',url=sources()['2115uk.tsv'],**d,proxy_epoch=t.epoch,sep_residual=t.sep-d['Sep'],pa_residual=t.pa-d['PA'])])
if __name__=='__main__':lookup().to_csv('records/cluster_history.csv',index=False)
