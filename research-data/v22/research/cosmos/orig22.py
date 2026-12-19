from pathlib import Path
import sources13,pandas as pd
D=Path('vault22');sources13.V=D
p=pd.read_csv('records/brick_visits.csv');sources13.fetch({r.url.split('=')[-1]:r.url for r in p.itertuples() if 'F158' not in r.visit})
