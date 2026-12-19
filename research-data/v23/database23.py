"""Add the v23 measurement tables to a fresh v22 SQLite database."""
import json
from pathlib import Path
import sqlite3
import sys


def upgrade(db, data):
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

    assert db.execute('SELECT count(*) FROM time_atlas').fetchone()[0] == 10842
    table('sightlines23', data['sky'])
    db.execute('''CREATE VIEW time_atlas23 AS SELECT * FROM time_atlas UNION ALL
                  SELECT name,zone,ra,dec,seconds,pc,source,idx,l,b FROM sightlines23''')
    images = data['images']
    table('products23', [dict(key=k, **{f:v for f,v in im.items() if f not in ('map','rows')})
                         for k,im in images.items()])
    table('photometry23', [dict(key=k,**r) for k,im in images.items() for r in im['rows']])
    table('webb_window23',data['window'])
    table('roman_fields23',data['brick'])
    table('roman_catalogs23',data['roman']['catalogs'])
    table('repeatability23',data['roman']['rows'])
    table('sn_bins23',data['roman']['bins'])
    table('alignments23',data['stellar']['rows'])
    table('perihelia23',[dict(body=k,**v) for k,v in data['orbit'].items()])
    table('sources23',data['sources'])
    table('morphology23',data['shapes'])
    table('sensitivity23',[dict(method=k,near=x['near'],isolated=x['isolated'])
                           for k,x in data['roman']['standardized'].items()])
    table('stellar_control23',[data['stellar']['control']])
    db.execute('''CREATE VIEW measurements23 AS
                  SELECT p.id,p.coord,p.band,p.start,p.release,m.* FROM products23 p
                  JOIN photometry23 m USING(key)''')
    assert db.execute('SELECT count(*) FROM time_atlas23').fetchone()[0] == 10844


if __name__ == '__main__':
    conn = sqlite3.connect(Path(sys.argv[1]).resolve().as_uri()+'?mode=rw',uri=True)
    with conn:
        conn.execute('BEGIN')
        upgrade(conn,json.loads(Path(sys.argv[2]).read_text()))
        assert conn.execute('PRAGMA integrity_check').fetchall()==[('ok',)]
    conn.close()
