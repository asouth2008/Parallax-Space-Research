"""Add the v28 measurement tables to a fresh v27 SQLite database."""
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

    assert db.execute("SELECT COUNT(*) FROM time_atlas27").fetchone()[0]==10856
    table('sightlines28',data['sky'])
    db.execute('CREATE VIEW time_atlas28 AS SELECT * FROM time_atlas27 UNION ALL SELECT name,zone,ra,dec,seconds,pc,source,idx,l,b FROM sightlines28')
    for k,rows in inv.items():
        assert k.isidentifier()
        table(k+'28',rows)
    db.execute('CREATE TABLE entity28 (entity TEXT PRIMARY KEY, name TEXT, atlas_key TEXT, alias TEXT, frame TEXT, branch TEXT)')
    db.executemany('INSERT INTO entity28 VALUES (?,?,?,?,?,?)',data['entities'])
    db.execute('CREATE TABLE relation28 (origin TEXT REFERENCES entity28(entity), target TEXT REFERENCES entity28(entity), meaning TEXT, evidence TEXT, method TEXT, test TEXT)')
    db.executemany('INSERT INTO relation28 VALUES (?,?,?,?,?,?)',data['edges'])
    db.execute("""CREATE VIEW paths28 AS SELECT a.*,e.entity,e.frame,e.branch FROM time_atlas28 a LEFT JOIN entity28 e
      ON a.source||':'||CAST(a.idx AS INTEGER) IN (e.atlas_key,e.alias)""")
    db.execute("""CREATE VIEW field_depth28 AS SELECT a.*,o.ra0,o.dec0,o.obs FROM anchors28 a LEFT JOIN orion_astrometry o USING(source_id)""")
    db.execute("""CREATE VIEW encounter28 AS SELECT g.*,i.x,i.y,i.z,i.vx,i.vy,i.vz,i.pmra,i.pmdec,
      s.p16,s.p50,s.p84 FROM gravity28 g JOIN m31_inputs i USING(sample,distance,halo)
      LEFT JOIN sensitivity28 s ON g.distance=761 AND g.sample=s.sample AND g.halo=s.halo AND g.mass=s.mass""")
    db.execute("""CREATE VIEW images28 AS SELECT p.*,v.release,v.rights FROM products28 p LEFT JOIN visits28 v ON p.id=v.product||'_i2d.fits'""")
    table('geometry28',[dict(site=k,minute=i,**dict(zip('east north equator polar pa altitude au minutes'.split(),r)))
         for k,v in data['j']['sites'].items() for i,r in enumerate(v['track'])])
    table('redshifts28',data['j']['models'])
    assert db.execute("SELECT COUNT(*) FROM paths28").fetchone()[0]==10860
    assert not db.execute('PRAGMA foreign_key_check').fetchall()
if __name__ == '__main__':
    conn=sqlite3.connect(Path(sys.argv[1]).resolve().as_uri()+'?mode=rw',uri=True)
    with conn:
        conn.execute('BEGIN')
        upgrade(conn,*[json.loads(Path(p).read_text()) for p in sys.argv[2:4]])
        assert conn.execute('PRAGMA integrity_check').fetchall()==[('ok',)]
    conn.close()
