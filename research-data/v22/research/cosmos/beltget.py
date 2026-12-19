from flashget import *
url=Path('flash/minor.api.url').read_text().replace('7C100','7C20')+'&full-prec=true'
run({'belt.api':url})
