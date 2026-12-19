"""Build the v26 viewer and database in a new directory, using the pinned v25 inputs."""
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
SCI=ROOT/'research-data'/'v26'
PIN='114527bd2d1b044155e270674ece6b4ae30bda84d5f9937cb3ee0bdb5940eed7'


def digest(p):
    with open(p,'rb') as f:
        return file_digest(f,'sha256').hexdigest()


def build(source, dest):
    dest.mkdir(parents=True,exist_ok=False)
    with TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        c=tmp/'cosmos'
        shutil.copytree(ROOT/'parallax'/'cosmos',c)
        for p in [*sorted((ROOT/'parallax'/'v23').iterdir()),*sorted((ROOT/'parallax'/'v24').iterdir()),*sorted((ROOT/'parallax'/'v25').iterdir()),*sorted((ROOT/'parallax'/'v26').iterdir())]:
            if p.suffix in {'.js','.py','.html'}:
                shutil.copyfile(p,c/p.name)
        db=dest/'sky.sqlite'
        if source.is_file():
            if digest(source)!=PIN:
                raise ValueError('Wrong v25 archive')
            with ZipFile(source) as z:
                for p in z.namelist():
                    if p.startswith(('cosmos/assets/','cosmos/figures24/','cosmos/figures25/')):
                        z.extract(p,tmp)
                with z.open('sky.sqlite') as src,db.open('xb') as dst:
                    shutil.copyfileobj(src,dst)
        else:
            assets=source/'cosmos'/'assets'
            if not assets.is_dir():assets=source.parent/'v22'/'research'/'cosmos'/'assets'
            shutil.copytree(assets,c/'assets')
            if (source/'cosmos'/'figures25').is_dir():
                shutil.copytree(source/'cosmos'/'figures24',c/'figures24')
                shutil.copytree(source/'cosmos'/'figures25',c/'figures25')
            else:
                shutil.copytree(source/'figures',c/'figures25')
                shutil.copytree(source.parent/'v24'/'figures',c/'figures24')
                shutil.copyfile(source.parent/'v24'/'evidence24',c/'assets'/'evidence24')
                shutil.copyfile(source.parent/'v23'/'evidence23',c/'assets'/'evidence23')
            shutil.copyfile(source/'evidence25' if (source/'evidence25').is_file() else assets/'evidence25',c/'assets'/'evidence25')
            shutil.copyfile(source/'sky.sqlite',db)
        if digest(db)!='2bb78614e3fee0a6be364dd28920da9a0c7b4b82067fa873ed9b4fb92b036ed4':
            raise ValueError('Wrong baseline database')
        shutil.copyfile(SCI/'evidence26',c/'assets'/'evidence26')
        shutil.copytree(SCI/'figures',c/'figures26')
        subprocess.run([sys.executable,'make.py'],cwd=c,check=True)
        html=dest/'Parallax-v26.html'
        shutil.copyfile(tmp/'Parallax.html',html)
        subprocess.run([sys.executable,str(SCI/'database26.py'),str(db),str(SCI/'evidence26'),str(SCI/'inventory26')],check=True)
        with sqlite3.connect(db) as conn:
            print(conn.execute('SELECT count(*) FROM products26').fetchone()[0],'source products')
        for p in (html,db):
            print(digest(p),p)


if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    parser.add_argument('--baseline',type=Path,default=ROOT/'research-data'/'v25')
    args=parser.parse_args()
    build(args.baseline,args.output)
