"""Add the v31 measurement tables to a fresh v30 SQLite database."""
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
    for k in ['knots','public','deep','mline','nline','footprint','echo','direction','epochs','forecast','blank','sensitivity','displaced','products']:
        rows=[{j:value(v) for j,v in t.items()} for t in csv.DictReader((root/(k+'.csv')).open())]
        table(k+'31',rows)
    db.execute("CREATE VIEW colors31 AS SELECT p.tag,p.beam,p.ra,p.dec,p.ap/q.ap AS f444_f200,p.coverage AS f444_n,q.coverage AS f200_n FROM knots31 p JOIN knots31 q ON p.tag=q.tag AND p.beam=q.beam WHERE p.band='444w' AND q.band='200w'")
    table('anchors31',data['sky'])
    table('passage31',data['light']['scores'])
    table('material31',data['material'])
    table('photometry31',data['transient'])
    table('activity31',[dict(sheet=k,**v) for k,v in inv.items()])
    db.execute("CREATE VIEW time_atlas31 AS SELECT * FROM time_atlas30 UNION ALL SELECT name,zone,ra,dec,seconds,pc,source,idx,l,b FROM anchors31")
    db.execute("CREATE VIEW beam31 AS SELECT a.name,a.pc,202.469+s.east/(3600*0.6795053316840935) AS ra,47.195+s.north/3600 AS dec,s.* FROM (SELECT 'central' AS field,* FROM mline31 UNION ALL SELECT 'north',* FROM nline31) s JOIN time_atlas30 a ON a.source='fields29' AND a.idx=0")
    db.execute("CREATE VIEW delay31 AS SELECT a.ra,a.dec,a.pc,b.* FROM passage31 b JOIN anchors31 a ON a.idx=1")
    db.execute("CREATE VIEW visits31 AS SELECT e.*,p.ra,p.dec,p.sha256 FROM epochs31 e JOIN products31 p ON e.id=p.id")
    db.execute("CREATE VIEW sequence31 AS SELECT fileSetName AS id,exposure_start_time AS utc,'v29' AS series FROM clock30 UNION ALL SELECT replace(id,'_cat.parquet',''),start,'v31' FROM forecast31")
    for k,n in [('beam31',1151),('delay31',8),('visits31',30),('sequence31',254),('time_atlas31',10866)]:
        assert db.execute('select count(*) from '+k).fetchone()[0]==n,k
    assert not db.execute('pragma foreign_key_check').fetchall()
if __name__ == '__main__':
    conn=sqlite3.connect(Path(sys.argv[1]).resolve().as_uri()+'?mode=rw',uri=True)
    with conn:
        conn.execute('BEGIN')
        upgrade(conn,*[json.loads(Path(p).read_text()) for p in sys.argv[2:4]])
        assert conn.execute('PRAGMA integrity_check').fetchall()==[('ok',)]
    conn.close()
