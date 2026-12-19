"""Add the v27 measurement tables to a fresh v26 SQLite database."""
import json,csv
from pathlib import Path
import sqlite3
import sys


def upgrade(db, data, inv):
    def table(name, rows):
        keys = list(dict.fromkeys(k for r in rows for k in r))
        def sql_type(k):
            v = next((r[k] for r in rows if r.get(k) is not None), None)
            return 'REAL' if isinstance(v, (float, int)) else 'TEXT'
        def convert(v):
            return json.dumps(v) if isinstance(v, (list,dict)) else v
        assert all(k.replace('.', '_').isidentifier() for k in keys)
        cols = ','.join('"' + k.replace('.', '_') + '" ' + sql_type(k) for k in keys)
        db.execute(f'CREATE TABLE {name} ({cols})')
        db.executemany(f'INSERT INTO {name} VALUES ('+','.join('?'*len(keys))+')',
                       [[convert(r.get(k)) for k in keys] for r in rows])

    assert db.execute("SELECT COUNT(*) FROM time_atlas26").fetchone()[0]==10854
    table('sightlines27',data['sky'])
    db.execute('CREATE VIEW time_atlas27 AS SELECT * FROM time_atlas26 UNION ALL SELECT name,zone,ra,dec,seconds,pc,source,idx,l,b FROM sightlines27')
    table('products27',data['products'])
    table('detectors27',[dict(obs=k,polygon=v) for k,v in inv['foot'].items()])
    for key,cols in [('sites','obs,position,start,filedate,in_v25'),('fresh','obs,start,filedate,visit_in_v26'),('webb','obs,program,target,filters,start_mjd,end_mjd,release_mjd,rights,in_prior')]:
        db.execute(f'CREATE TABLE {key}27 ({cols})')
        db.executemany(f'INSERT INTO {key}27 VALUES ('+','.join('?' for _ in cols.split(','))+')',inv[key])
    def parse(k,x):
        if x=='':return None
        if k in ('source','first','field','series'):return x
        try:return float(x)
        except ValueError:return x
    for name in 'registered stars iphas slices pairing cells events control photometry recovery windows'.split():
        with Path(__file__).with_name(name+'.csv').open() as f:
            table(name+'27',[{k:parse(k,v) for k,v in s.items()} for s in csv.DictReader(f)])
    table('fractions27',[dict(field=k,**dict(zip('bright faint blue red n matched fixed west east'.split(),r))) for k,s in data['cyg'].items() for r in s['frac']])
    table('sectors27',[{k:v for k,v in r.items() if k!='fold'} for r in data['clock']['rows']])
    db.execute("CREATE VIEW context27 AS SELECT s.*, p.start,p.url, d.polygon FROM stars27 s LEFT JOIN products27 p ON p.obs=s.first LEFT JOIN detectors27 d ON d.obs=s.first")
    db.execute("CREATE VIEW transits27 AS SELECT e.*,s.pred,e.sec-s.pred AS from_sector_prediction FROM events27 e JOIN sectors27 s USING(sector)")
    assert db.execute('SELECT count(DISTINCT source) FROM context27').fetchone()[0]==252
    assert db.execute("SELECT COUNT(*) FROM time_atlas27").fetchone()[0]==10856
if __name__ == '__main__':
    conn=sqlite3.connect(Path(sys.argv[1]).resolve().as_uri()+'?mode=rw',uri=True)
    with conn:
        conn.execute('BEGIN')
        upgrade(conn,*[json.loads(Path(p).read_text()) for p in sys.argv[2:4]])
        assert conn.execute('PRAGMA integrity_check').fetchall()==[('ok',)]
    conn.close()
