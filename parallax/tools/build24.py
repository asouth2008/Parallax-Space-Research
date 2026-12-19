"""Build the v24 viewer and database in a new directory, using the pinned v23 inputs."""
from pathlib import Path
from hashlib import file_digest
from argparse import ArgumentParser
import shutil
import sqlite3
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT=Path(__file__).resolve().parents[2]
SCI=ROOT/'research-data'/'v24'
PIN='f1a9fe5ac8fcb906e59e8f78f1e9acbf782c0e300018e45483eb84035e8c1a47'


def digest(p):
    with open(p,'rb') as f:
        return file_digest(f,'sha256').hexdigest()


def build(source, dest):
    dest.mkdir(parents=True,exist_ok=False)
    with TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        c=tmp/'cosmos'
        shutil.copytree(ROOT/'parallax'/'cosmos',c)
        for p in [*sorted((ROOT/'parallax'/'v23').iterdir()),*sorted((ROOT/'parallax'/'v24').iterdir())]:
            if p.suffix in {'.js','.py','.html'}:
                shutil.copyfile(p,c/p.name)
        db=dest/'sky.sqlite'
        if source.is_file():
            if digest(source)!=PIN:
                raise ValueError('Wrong v23 archive')
            with ZipFile(source) as z:
                for p in z.namelist():
                    if p.startswith('cosmos/assets/'):
                        z.extract(p,tmp)
                with z.open('sky.sqlite') as src,db.open('xb') as dst:
                    shutil.copyfileobj(src,dst)
        else:
            assets=source/'cosmos'/'assets'
            if not assets.is_dir():assets=source.parent/'v22'/'research'/'cosmos'/'assets'
            shutil.copytree(assets,c/'assets')
            shutil.copyfile(source/'evidence23' if (source/'evidence23').is_file() else assets/'evidence23',c/'assets'/'evidence23')
            shutil.copyfile(source/'sky.sqlite',db)
        if digest(db)!='64e0b3f52f8113833ce07230f3340c8965c33bbd710b5296660780d31e7a8284':
            raise ValueError('Wrong baseline database')
        shutil.copyfile(SCI/'evidence24',c/'assets'/'evidence24')
        shutil.copytree(SCI/'figures',c/'figures24')
        subprocess.run([sys.executable,'make.py'],cwd=c,check=True)
        html=dest/'Parallax-v24.html'
        shutil.copyfile(tmp/'Parallax.html',html)
        subprocess.run([sys.executable,str(SCI/'database24.py'),str(db),str(SCI/'evidence24'),str(SCI/'inventory24')],check=True)
        with sqlite3.connect(db) as conn:
            print(conn.execute('SELECT count(*) FROM photometry24').fetchone()[0],'aperture trials')
        for p in (html,db):
            print(digest(p),p)


if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    parser.add_argument('--baseline',type=Path,default=ROOT/'research-data'/'v23')
    args=parser.parse_args()
    build(args.baseline,args.output)
