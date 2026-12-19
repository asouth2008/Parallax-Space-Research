"""Add the v29 measurement tables to a fresh v28 SQLite database."""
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
    for k in ['perspective','products','forces','mass','curves','tracers','hi','poles','pole_draws','pairs','dust29','rotation29','phase','estimates','webb','lanes']:
        rows=[{('satDistance' if j=='d' else j):value(v) for j,v in t.items()} for t in csv.DictReader((root/(k+'.csv')).open())]
        table(k if k.endswith('29') else k+'29',rows)
    table('catalogs29',sum([json.loads((root/(n+'.json')).read_text()) for n in ['train','control29']],[]))
    table('sightlines29',data['sky'])
    table('activity29',[dict(sheet=k,**v) for k,v in inv.items()])
    table('links29',data['links'])
    table('cycles29',[dict(period=data['clock']['P'],periodTest=data['clock']['P2'],transfer=data['clock']['r'],estimates=data['alias']['tests'],forecast=data['alias']['minUT'])])
    db.execute("CREATE VIEW time_atlas29 AS SELECT * FROM time_atlas28 UNION ALL SELECT name,zone,ra,dec,seconds,pc,source,idx,l,b FROM sightlines29")
    db.execute("CREATE VIEW spin_orbit29 AS SELECT p.*,e.mass,e.pmra,e.pmdec,e.peri,e.time FROM poles29 p JOIN encounter28 e ON p.sample=e.sample AND p.D=e.distance AND p.halo=e.halo")
    db.execute("CREATE VIEW neighbors29 AS SELECT f.*,m.distance,m.vlos_systemic FROM forces29 f JOIN m31_members m ON m.key=f.key")
    db.execute("CREATE VIEW modulation29 AS SELECT p.*,c.sha256,c.created,c.filedate,c.context,e.aper02_flux,e.aper04_flux,b.rel AS earlier FROM phase29 p JOIN catalogs29 c USING(id) JOIN estimates29 e USING(id) LEFT JOIN pulse_curves25 b ON b.obs=p.id")
    db.execute("CREATE VIEW fields29 AS SELECT a.name,a.pc,a.source,a.idx,l.*,p.id,p.start,p.release FROM links29 l JOIN time_atlas29 a ON l.host=a.source||':'||cast(a.idx AS INTEGER) LEFT JOIN products29 p ON substr(p.tag,1,1)=l.prefix")
    assert db.execute("SELECT COUNT(*) FROM spin_orbit29").fetchone()[0]==48
    assert db.execute("SELECT COUNT(*) FROM neighbors29").fetchone()[0]==384
    assert db.execute("SELECT COUNT(*) FROM modulation29").fetchone()[0]==190
    assert not db.execute("pragma foreign_key_check").fetchall()
if __name__ == '__main__':
    conn=sqlite3.connect(Path(sys.argv[1]).resolve().as_uri()+'?mode=rw',uri=True)
    with conn:
        conn.execute('BEGIN')
        upgrade(conn,*[json.loads(Path(p).read_text()) for p in sys.argv[2:4]])
        assert conn.execute('PRAGMA integrity_check').fetchall()==[('ok',)]
    conn.close()
