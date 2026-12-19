"""Add the v25 measurement tables to a fresh v24 SQLite database."""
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

    assert db.execute("SELECT COUNT(*) FROM time_atlas24").fetchone()[0]==10849
    table('sightlines25',data['sky'])
    db.execute('CREATE VIEW time_atlas25 AS SELECT * FROM time_atlas24 UNION ALL SELECT name,zone,ra,dec,seconds,pc,source,idx,l,b FROM sightlines25')
    for k,cols in [('sites','obs,program,start,filedate,detector,band,position,release_mjd'),('recent','obs,start,filedate'),('webb','obs,program,target,band,start_mjd,end_mjd,release_mjd,seen24')]:
        db.execute(f'CREATE TABLE {k}25 ({cols})')
        db.executemany(f'INSERT INTO {k}25 VALUES ('+','.join('?' for q in cols.split(','))+')',inv[k])
    table('products25',data['products'])
    table('native25',data['roman']['records'])
    table('bands25',[dict(fieldBand=k,**q) for k,v in data['roman']['tests'].items() for q in v['epochs']])
    table('changes25',[dict(fieldBand=k,pair=q['pair'],**r) for k,v in data['roman']['tests'].items() for q in v['contrasts'] for r in q['tests']])
    for k in ['curves','groups','window','pairs']:table('pulse_'+k+'25',data['pulse'][k])
    table('peg_matches25',data['peg']['pairs'])
    table('peg_counts25',data['peg']['rows'])
    table('line_sources25',[{k:v for k,v in g.items() if k!='lines'} for g in data['lines']])
    table('lines25',[dict(id=g['id'],line=k,**v) for g in data['lines'] for k,v in g['lines'].items()])
    table('joins25',data['joins'])
    table('continuum25',[dict(id=g['id'],**v) for g in data['other'] for v in g['bins']])
    db.execute('CREATE VIEW roman25 AS SELECT p.obs,p.release,p.filedate,p.url,n.* FROM native25 n JOIN products25 p USING(id)')
    db.execute('CREATE VIEW spectrum25 AS SELECT s.key, s.z, s.age, p.release, p.url, l.* FROM lines25 l JOIN line_sources25 s USING(id) JOIN products25 p USING(id)')
    assert db.execute("SELECT COUNT(*) FROM time_atlas25").fetchone()[0]==10853
    assert db.execute("SELECT COUNT(*) FROM spectrum25").fetchone()[0]==11
    assert db.execute("SELECT COUNT(*) FROM roman25").fetchone()[0]==51

if __name__ == '__main__':
    conn=sqlite3.connect(Path(sys.argv[1]).resolve().as_uri()+'?mode=rw',uri=True)
    with conn:
        conn.execute('BEGIN')
        upgrade(conn,*[json.loads(Path(p).read_text()) for p in sys.argv[2:4]])
        assert conn.execute('PRAGMA integrity_check').fetchall()==[('ok',)]
    conn.close()
