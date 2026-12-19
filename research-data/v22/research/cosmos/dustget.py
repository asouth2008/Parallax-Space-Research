from unionfetch import *
import re
urls=re.findall('https[^"]*carina[^"]*fits',Path('union/ero').read_text())
run({u.split('_')[-3]+'.fits':u for u in urls})
