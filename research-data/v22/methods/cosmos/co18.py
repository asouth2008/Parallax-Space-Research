from alma18 import *
path='/phangs/RELEASES/PHANGS-ALMA/'
page='https://www.canfar.net/storage/list'+path
dl='https://ws-cadc.canfar.net/minoc/files/vault'+path
def get():
 d={'by_galaxy':page+'by_galaxy','dir1317':page+'by_galaxy/ngc1317','sample.fits':dl+'phangs_sample_table_v1p6.fits','sample.txt':dl+'phangs_sample_table_v1p6_README.txt'}
 for l in (V/'alma4').read_text().splitlines():
  if 'ngc1317' in l.lower() and '2017.1.00886.L' in l:
   key=l.split(',')[0].replace(':','_').replace('/','_')
   d[key]='https://almascience.eso.org/almadata/lp/PHANGS/phangs_groups/group.'+key+'.lp_schinner/'
 sources13.fetch(d)
if __name__=='__main__':get()
