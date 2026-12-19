from flashget import *
url=Path('flash/minor.api.url').read_text().replace('7C100','7C50')+'&full-prec=true'
run({'rocks.api':url,'HUV.pdf':'https://www.cambridge.org/core/services/aop-cambridge-core/content/view/CCC3F69058AA2E0B9909B46778B1093F/S0252921100009702a.pdf/a-geometric-determination-of-the-distance-to-sn-1987a-and-the-lmc.pdf','pn.pdf':'https://arxiv.org/pdf/2202.04077','webpaper.pdf':'https://arxiv.org/pdf/2307.12527'})
