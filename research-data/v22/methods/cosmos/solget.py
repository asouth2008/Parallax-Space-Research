import fetchmotion as fm
from pathlib import Path
fm.root=Path('sol');fm.root.mkdir(exist_ok=True)
def d(n):return 'https://sdo.gsfc.nasa.gov/assets/img/browse/2024/05/%02d/'%n
if __name__=='__main__':
 fm.run({'index%d'%n:d(n) for n in range(6,12)})
