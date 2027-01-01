"""Add the v33 measurement tables to a fresh v32 SQLite database."""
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
    for k in 'products knots peaks swap rim screen series sight stress training windows release status f129'.split():
        rows=[{j:value(v) for j,v in t.items()} for t in csv.DictReader((root/(k+'.csv')).open())]
        table(k+'33',rows)
    table('apertures33',json.loads((root/'swap.json').read_text())['info'])
    table('anchors33',data['sky'])
    table('clock33',data['quad']['models'])
    table('fields33',data['rim']['summary'])
    table('checks33',data['cal']['tiles'])
    table('activity33',[dict(sheet=k,**v) for k,v in inv.items()])
    db.execute("CREATE VIEW time_atlas33 AS SELECT * FROM time_atlas32 UNION ALL SELECT name,zone,ra,dec,seconds,pc,source,idx,l,b FROM anchors33")
    db.execute("CREATE VIEW lens33 AS SELECT s.image,s.band,s.RA,s.Dec,s.mask,m.* FROM sight33 s JOIN clock33 m ON m.[set]=s.band")
    db.execute("CREATE VIEW audit33 AS SELECT p.id,p.start,p.suspectPSF,s.nearest,s.neighborFlux,s.neighborFlag FROM series33 p JOIN swap33 s USING(seq)")
    db.execute("CREATE VIEW hold33 AS SELECT p.start,p.id,p.v,p.err,c.flux,c.wide,c.prediction,c.central_DQ0 FROM series33 p JOIN checks33 c ON c.seq=p.seq")
    db.execute("CREATE VIEW gaslink33 AS SELECT w.*,g.east,g.north,g.v,g.sn,g.pred,b.pa,b.heat,b.jet FROM windows33 w JOIN gas32 g USING(field,idx) JOIN beam31 b ON b.east=g.east AND b.north=g.north AND b.field=CASE g.field WHEN 'm' THEN 'central' ELSE 'north' END")
    db.execute("CREATE VIEW sectors33 AS SELECT a.ra,a.dec,a.pc,s.* FROM rim33 s JOIN anchors32 a ON a.source='shell32'")
    assert db.execute('SELECT count(*) FROM f12933 JOIN sequence31 USING(id)').fetchone()[0]==254
    for k,n in [('time_atlas33',10876),('gaslink33',1151),('hold33',4),('sectors33',36)]:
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
