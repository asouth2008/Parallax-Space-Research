from flashget import *
url=Path('flash/belt.api.url').read_text().replace('7C20','7C10').replace('spkid,full_name,a,e,i,om,w,ma,epoch,diameter,H,per,q,ad,albedo','spkid,a,diameter,epoch')
run({'small.api':url})
