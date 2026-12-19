"""Add the v26 measurement tables to a fresh v25 SQLite database."""
import json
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

    assert db.execute("SELECT COUNT(*) FROM time_atlas25").fetchone()[0]==10853
    table('sightlines26',data['sky'])
    db.execute('CREATE VIEW time_atlas26 AS SELECT * FROM time_atlas25 UNION ALL SELECT name,zone,ra,dec,seconds,pc,source,idx,l,b FROM sightlines26')
    table('products26',data['products'])
    for key,cols in [('sites','obs,position,start,filedate,in_v25'),('fresh','obs,start,filedate,visit_in_v25'),('webb','obs,program,target,kind,start_mjd,end_mjd,release_mjd,rights,in_v25')]:
        db.execute(f'CREATE TABLE {key}26 ({cols})')
        db.executemany(f'INSERT INTO {key}26 VALUES ('+','.join('?' for _ in cols.split(','))+')',inv[key])
    c,p,u=data['cy'],data['peg'],data['ifu']
    for k in ['tests','groups','checks','fits']:table('cyg_'+k+'26',c[k])
    table('cyg_pairs26',[dict(field=v['field'],**m) for v in c['plates'] for m in v['marks']])
    for k in ['depth','reg','rows','pairs','cross']:table('peg_'+k+'26',p[k])
    table('apertures26',[r for t in u['records'].values() for r in t])
    table('trials26',u['geo']['trials'])
    table('geometry26',[{k:v for k,v in u['geo'].items() if k not in ['@-170','500@399','trials']}])
    table('predictions26',[dict(center=k,**u['geo'][k]) for k in ['@-170','500@399']])
    table('samples26',[dict(series=k,micron=a,uJy=b) for k,q in u['spectra'].items() for a,b in q])
    db.execute("CREATE VIEW fields26 AS SELECT t.*,p.start,p.url,q.start AS second_start,q.url AS second_url FROM cyg_tests26 t JOIN products26 p ON p.id=t.obs||'_cat.parquet' JOIN products26 q ON q.id=t.second||'_cat.parquet'")
    db.execute("CREATE VIEW colors26 AS SELECT *,m-n AS color,358.3124279166667+x/(3600*0.926512797846906) AS ra,22.10241111111111+y/3600 AS dec FROM peg_pairs26")
    assert db.execute("SELECT COUNT(*) FROM fields26").fetchone()[0]==85
    assert db.execute("SELECT COUNT(*) FROM time_atlas26").fetchone()[0]==10854

if __name__ == '__main__':
    conn=sqlite3.connect(Path(sys.argv[1]).resolve().as_uri()+'?mode=rw',uri=True)
    with conn:
        conn.execute('BEGIN')
        upgrade(conn,*[json.loads(Path(p).read_text()) for p in sys.argv[2:4]])
        assert conn.execute('PRAGMA integrity_check').fetchall()==[('ok',)]
    conn.close()
