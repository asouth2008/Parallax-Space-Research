from pathlib import Path
import fetchmotion as fm
fm.root=Path('pair');fm.root.mkdir(exist_ok=True)
run=fm.run
if __name__=='__main__':
 url='https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/ApJS/254/42/catalog&-out.all&-out.max=130000&Plx=%3E36'
 run({'hg.tsv':url,'read':'https://cdsarc.cds.unistra.fr/ftp/J/ApJS/254/42/ReadMe','orb':'https://crf.usno.navy.mil/data_products/WDS/orb6/orb6orbits.txt','orb2':'https://www.astro.gsu.edu/wds/orb6/orb6orbits.txt','format':'https://www.astro.gsu.edu/wds/orb6/orb6format.txt','brandtpdf':'https://arxiv.org/pdf/2105.11662'})
