from fetchmotion import *
d={}
for n in ['1999','2024']:
 s=BeautifulSoup((root/(n+'page')).read_bytes(),'html.parser')
 a=[a['href'] for a in s.select('a[href]') if 'assets.science' in a['href']]
 d['view'+n+'.jpg']=a[3]
 if n=='2024':d['stars.jpg']=a[6]
run(d)
