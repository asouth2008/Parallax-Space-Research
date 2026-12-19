from pathlib import Path
import sources13
filters=['182m','187n','212n','405n','410m','466n']
def urls():
 return {k+'.fits':'https://g-92a536.55ba.08cc.data.globus.org/releases/v1.7-2026.09/brick/catalogs/f'+k+'_merged_o001_indivexp_merged_resbgsub_m7_dao_basic_vetted.fits' for k in filters}
if __name__=='__main__':
 sources13.V=Path('uf22');sources13.V.mkdir(exist_ok=True);sources13.fetch(urls())
