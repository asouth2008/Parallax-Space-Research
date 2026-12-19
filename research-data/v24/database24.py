"""Add the v24 measurement tables to a fresh v23 SQLite database."""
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

    assert db.execute("SELECT count(*) FROM time_atlas23").fetchone()[0]==10844
    table('sightlines24',data['sky'])
    db.execute('CREATE VIEW time_atlas24 AS SELECT * FROM time_atlas23 UNION ALL SELECT name,zone,ra,dec,seconds,pc,source,idx,l,b FROM sightlines24')
    db.execute('CREATE TABLE roman_release24(obs_id TEXT,program TEXT,filter TEXT,start_mjd REAL,end_mjd REAL,release_mjd REAL,ra REAL,dec REAL,exptime REAL)')
    db.executemany('INSERT INTO roman_release24 VALUES (?,?,?,?,?,?,?,?,?)',inv['roman'])
    db.execute('CREATE TABLE wfi01_24(obs_id TEXT,program INTEGER,start TEXT,end TEXT,filedate TEXT,ra REAL,dec REAL,filter TEXT,in_v23 INTEGER,acquired INTEGER)')
    db.executemany('INSERT INTO wfi01_24 VALUES (?,?,?,?,?,?,?,?,?,?)',inv['file'])
    for name in ['survey','products','webb','brick','warm','registration']:
        table(name+'24',data[name])
    table('grids24',[dict(key=k,**r) for k,r in data['grids'].items()])
    for name in ['bins','track','wide','standard']:
        table(name+'24',data['series'][name])
    q=data['series']['outlier']
    table('pulse24',[dict(obs_id=r['id'],ra=q['ra'],dec=q['dec'],**{k:v[i] for k,v in q.items() if isinstance(v,list)}) for i,r in enumerate(data['series']['track'])])
    for kind in ['phot','sides','rings','peaks','ranks']:
        table(kind+'24',[dict(field=k,**r) for k,v in data['images'].items() for r in v.get(kind,[])])
    db.execute('CREATE VIEW photometry24 AS SELECT p.obs_id,p.band,p.start,p.release,h.* FROM phot24 h JOIN grids24 g ON g.key=h.id JOIN products24 p ON p.id=g.id')
    db.execute('CREATE VIEW curve24 AS SELECT p.start,p.release,p.band,t.* FROM pulse24 t JOIN products24 p ON t.obs_id=p.obs_id WHERE p.id LIKE "%.parquet"')
    assert db.execute("SELECT count(*) FROM time_atlas24").fetchone()[0]==10849
    assert db.execute("SELECT count(*) FROM curve24").fetchone()[0]==41
    assert db.execute("SELECT count(*) FROM photometry24").fetchone()[0]==30

if __name__ == '__main__':
    conn=sqlite3.connect(Path(sys.argv[1]).resolve().as_uri()+'?mode=rw',uri=True)
    with conn:
        conn.execute('BEGIN')
        upgrade(conn,*[json.loads(Path(p).read_text()) for p in sys.argv[2:4]])
        assert conn.execute('PRAGMA integrity_check').fetchall()==[('ok',)]
    conn.close()
