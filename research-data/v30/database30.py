"""Add the v30 measurement tables to a fresh v29 SQLite database."""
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
        if s=='':return None
        try:return float(s)
        except ValueError:return s
    root=Path(sys.argv[2]).parent
    for k in ['sightlines','sectors','robustness','slit','rays','apertures','products','repeat','coverage']:
        rows=[{('shift'+j if j in ['N','S','E','W'] else j):value(v) for j,v in t.items()} for t in csv.DictReader((root/(k+'.csv')).open())]
        table(k+'30',rows)
    table('anchors30',data['sky'])
    table('cosmology30',data['lens']['epochs'])
    table('activity30',[dict(sheet=k,**v) for k,v in inv.items()])
    db.execute("CREATE VIEW time_atlas30 AS SELECT * FROM time_atlas29 UNION ALL SELECT name,zone,ra,dec,seconds,pc,source,idx,l,b FROM anchors30")
    db.execute("CREATE VIEW gas30 AS SELECT a.name,a.pc,a.ra+s.east/(3600*0.6795053316840935) AS ra,a.dec+s.north/3600 AS dec,s.*,b.slope FROM sightlines30 s JOIN sectors30 b USING(sector) JOIN time_atlas29 a ON a.source='fields29' AND a.idx=0")
    db.execute("CREATE VIEW images30 AS SELECT a.name,a.ra,a.dec,b.seconds-a.seconds AS light_gap,r.*,m.east,m.north,m.rank FROM rays30 r JOIN apertures30 m USING(image) JOIN anchors30 a ON a.idx=0 JOIN anchors30 b ON b.idx=1 WHERE m.q=0.66 AND m.angle=5")
    db.execute("CREATE VIEW clock30 AS SELECT c.*,p.aper02_flux AS prior_flux FROM coverage30 c JOIN modulation29 p ON p.id=c.fileSetName WHERE c.in29=1")
    for k,n in [('gas30',676),('images30',4),('clock30',190)]:
        assert db.execute('select count(*) from '+k).fetchone()[0]==n
    assert not db.execute('pragma foreign_key_check').fetchall()
if __name__ == '__main__':
    conn=sqlite3.connect(Path(sys.argv[1]).resolve().as_uri()+'?mode=rw',uri=True)
    with conn:
        conn.execute('BEGIN')
        upgrade(conn,*[json.loads(Path(p).read_text()) for p in sys.argv[2:4]])
        assert conn.execute('PRAGMA integrity_check').fetchall()==[('ok',)]
    conn.close()
