from skynodes import *
from scipy.signal import welch,butter,sosfiltfilt,windows
from scipy.stats import spearmanr
from astropy import units as u
import h5py
D=Path('vault22')
def chirp():
 z=json.loads((D/'gw.json').read_text())['events'];a=pd.DataFrame(z).T.reset_index(names='event');print(a.shape)
 cols=['event','commonName','GPS','catalog.shortName','jsonurl','network_matched_filter_snr','p_astro']+[k+q for k in ['redshift','chirp_mass_source','mass_1_source','mass_2_source','luminosity_distance'] for q in ['','_lower','_upper']]
 a=a[cols].rename(columns={'catalog.shortName':'catalog','chirp_mass_source':'chirp','luminosity_distance':'mpc','mass_1_source':'m1','mass_2_source':'m2','network_matched_filter_snr':'snr'})
 for k in ['redshift','chirp','mpc','m1','m2','snr','GPS']:a[k]=a[k].astype(float)
 a['epoch']=Time(a.GPS.values,format='gps').utc.isot
 a['detector']=a.chirp*(1+a.redshift)
 a['t30']=5./256*(4.92549095e-6*a.detector)**(-5/3)*(np.pi*30)**(-8/3)
 a['isco']=1/(6**1.5*np.pi*4.92549095e-6*(a.m1+a.m2)*(1+a.redshift))
 save('wave_catalog',a);d=a.dropna(subset=['m1','m2','redshift','mpc','chirp'])
 print(len(d),d.nlargest(3,'chirp')[['commonName','m1','m2','redshift']])
 gps=z['GW150914-v4']['GPS'];fs=4096;wave=[];test=[]
 for h in ['H1','L1']:
  with h5py.File(D/(h+'.h5')) as f:
   v=f['strain/Strain'][:];t=np.arange(len(v))/fs+(f['meta/GPSstart'][()]-gps);assert np.isfinite(v).all()
   y,p=welch(v[:int(fs*13)],fs=fs,nperseg=fs*2,noverlap=fs,average='median')
   fr=np.fft.rfftfreq(len(t),1/fs);h1=np.fft.rfft(v*windows.tukey(len(t),.125))/np.sqrt(np.interp(fr,y,p))
   wave.append(np.fft.irfft(h1))
 for low,hi in [(35,350),(35,200),(40,275),(45,350)]:
  u,v=sosfiltfilt(butter(4,[low,hi],btype='band',fs=fs,output='sos'),np.array(wave),axis=1)
  lag=np.arange(-41,42);u=u/np.std(u[t<-2]);v=v/np.std(v[t<-2])
  if low==35 and hi==350:
   keep=(t>-.26)&(t<.12)
   f=pd.DataFrame(dict(ms=t[keep]*1000,H=u[keep],L=v[keep]));save('wave_strain',f)
  for start in [-.20,-.12,-.07]:
   ii=np.where((t>=start)&(t<=.04))[0];A=u[ii];B=-v[ii[None,:]-lag[:,None]];corr=B@A/(np.linalg.norm(B,axis=1)*np.linalg.norm(A))
   j=np.argmax(corr);test.append([low,hi,start,lag[j],lag[j]/fs*1000,corr[j]])
 r=pd.DataFrame(test,columns='low high start samples delay_ms similarity'.split());print(r.round(4).to_string(index=False));save('wave_lags',r)
 pack('wave22',dict(a=compact(d['commonName epoch catalog m1 m2 mpc snr redshift chirp detector t30 isco'.split()],6),strain=compact(f,4),lags=compact(r)))
def radio():
 p=pd.read_csv(R/'pulsar_motion.csv');m={}
 for entry in Path('vault21/timing.txt').read_text().split('@'):
  z={x.split()[0]:x.split()[1:] for x in entry.splitlines() if x.split()}
  if 'DM' in z:m[z['PSRJ'][0]]=float(z['DM'][0])
 p['DM']=p.name.map(m);p=p[p.DM>0].copy();p['ne']=p.DM/p.pc
 p=p[['name','pc','l','b','DM','ne']];p['idx']=p.index
 t=pd.read_csv(D/'FRBs_base.csv');s=t[(t.z>0)&(t.DM>0)&t.ra.notna()&t.dec.notna()].copy().reset_index(drop=True);s['idx']=s.index
 s['mpc']=cos.comoving_distance(s.z.values).value;s['gyr']=cos.lookback_time(s.z.values).value
 c=SkyCoord(s.ra.values,s.dec.values,unit='deg').galactic;s['l']=c.l.deg;s['b']=c.b.deg
 for a in [p,s]:
  a['sweep_ms']=4.148808*a.DM*(.4**-2-.8**-2)
 z=s[s.z>=.02];rho=spearmanr(z.z,z.DM).statistic;print(len(s),len(z),rho,len(p),p["ne"].median())
 save('radio_bursts',s);save('radio_pulsars',p)
 print(s[s.z>.9][['Name','z','DM','sweep_ms']])
 pack('radio22',dict(fr=compact(s['Name ra dec idx z DM mpc gyr l b sweep_ms'.split()],7),ps=compact(p,7),rho=rho,n=len(z)))
 t=pd.read_csv(R/'probe_links.csv');rows=[]
 for r in z.itertuples():rows.append([r.Name,6,r.ra,r.dec,r.gyr*31557600e9,r.mpc*1e6,'burst',r.idx,r.l,r.b])
 g=SkyCoord(83.86661458,-69.26974,unit='deg').galactic
 rows.append(['SN 1987A · ring',3,83.86661458,-69.26974,50000*1.02927125e8,50000,'shock',0,g.l.deg,g.b.deg])
 a=pd.concat([t,pd.DataFrame(rows,columns=t.columns)],ignore_index=True);save('signal_links',a);pack('sky22',compact(a,11));print('total',10740+len(a))
if __name__=='__main__':chirp();radio()
