"""Add the v32 measurement tables to a fresh v31 SQLite database."""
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
        assert all(('k'+k.replace('.', '_')).isidentifier() for k in keys)
        cols = ','.join('"' + k.replace('.', '_') + '" ' + sql_type(k) for k in keys)
        db.execute(f'CREATE TABLE {name} ({cols})')
        db.executemany(f'INSERT INTO {name} VALUES ('+','.join('?'*len(keys))+')',
                       [[convert(r.get(k)) for k in keys] for r in rows])

    assert db.execute("SELECT count(*) FROM paths28").fetchone()[0]==10860
    def value(s):
        if s in ('','nan'):return None
        try:return float(s)
        except ValueError:return s
    root=Path(__file__).resolve().parent
    for k in ['products','tiles32','gas32','colors32','counterparts','shell','south','checksouth','sweep','status']:
        rows=[{j:value(v) for j,v in t.items()} for t in csv.DictReader((root/(k+'.csv')).open())]
        table(k if k.endswith('32') else k+'32',rows)
    table('anchors32',data['sky'])
    table('rays32',data['rays'])
    table('plates32',data['plates'])
    table('strict32',data['strict'])
    table('folds32',data['flow']['folds'])
    table('disk32',data['flow']['fits'])
    table('activity32',[dict(sheet=k,**v) for k,v in inv.items()])
    db.execute("CREATE VIEW time_atlas32 AS SELECT * FROM time_atlas31 UNION ALL SELECT name,zone,ra,dec,seconds,pc,source,idx,l,b FROM anchors32")
    db.execute("CREATE VIEW doppler32 AS SELECT b.ra,b.dec,b.pc,b.pa,b.co,b.jet,g.* FROM gas32 g JOIN beam31 b ON b.east=g.east AND b.north=g.north AND b.field=CASE g.field WHEN 'm' THEN 'central' ELSE 'north' END")
    db.execute("CREATE VIEW layers32 AS SELECT a.pc,a.seconds,b.*,c.f444_f200 FROM anchors32 a JOIN counterparts32 b ON a.name='UDS '||b.tag JOIN colors31 c ON c.tag=b.tag AND c.beam=0.28")
    db.execute("CREATE VIEW echoes32 AS SELECT p.maxcorner,p.p50,r.*,s.release FROM rays32 r JOIN plates32 p USING(start,end) JOIN status32 s ON substr(s.id,10,3)=printf('%03d',r.end)")
    db.execute("CREATE VIEW tri32 AS SELECT a.ra,a.dec,a.pc,s.*,a.pc*s.radius/206264.806 AS radius_pc FROM shell32 s JOIN anchors32 a ON a.source='shell32'")
    for k,n in [('time_atlas32',10873),('doppler32',1151),('layers32',4),('echoes32',12),('tri32',108)]:
        count=db.execute('select count(*) from '+k).fetchone()[0]
        assert count==n,(k,count)
    assert not db.execute('pragma foreign_key_check').fetchall()
if __name__ == '__main__':
    conn=sqlite3.connect(Path(sys.argv[1]).resolve().as_uri()+'?mode=rw',uri=True)
    with conn:
        conn.execute('BEGIN')
        upgrade(conn,*[json.loads(Path(p).read_text()) for p in sys.argv[2:4]])
        assert conn.execute('PRAGMA integrity_check').fetchall()==[('ok',)]
    conn.close()
