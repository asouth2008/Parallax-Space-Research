"""Build the v23 viewer and database in a new directory, using the pinned v22 inputs."""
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
SCI=ROOT/'research-data'/'v23'
PIN='6ed7c5817ed911aae00f7a10b8cfc9400c1159802be7b584bc4a97254a4dbd18'


def digest(p):
    with open(p,'rb') as f:
        return file_digest(f,'sha256').hexdigest()


def build(source, dest):
    dest.mkdir(parents=True,exist_ok=False)
    with TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        c=tmp/'cosmos'
        shutil.copytree(ROOT/'parallax'/'cosmos',c)
        for p in (ROOT/'parallax'/'v23').iterdir():
            if p.suffix in {'.js','.py','.html'}:
                shutil.copyfile(p,c/p.name)
        db=dest/'sky.sqlite'
        if source.is_file():
            if digest(source)!=PIN:
                raise ValueError('Wrong v22 archive')
            with ZipFile(source) as z:
                for p in z.namelist():
                    if p.startswith('cosmos/assets/'):
                        z.extract(p,tmp)
                with z.open('sky.sqlite') as src,db.open('xb') as dst:
                    shutil.copyfileobj(src,dst)
        else:
            shutil.copytree(source/'cosmos'/'assets',c/'assets')
            shutil.copyfile(source/'sky.sqlite',db)
        if digest(db)!='8aca01f55ca41b2be39f43626aa17995a30b6de5100541e526c2e6c250409963':
            raise ValueError('Wrong baseline database')
        shutil.copyfile(SCI/'evidence23',c/'assets'/'evidence23')
        subprocess.run([sys.executable,'make.py'],cwd=c,check=True)
        html=dest/'Parallax-v23.html'
        shutil.copyfile(tmp/'Parallax.html',html)
        subprocess.run([sys.executable,str(SCI/'database23.py'),str(db),str(SCI/'evidence23')],check=True)
        with sqlite3.connect(db) as conn:
            print(conn.execute('SELECT count(*) FROM measurements23').fetchone()[0],'Webb measurements')
        for p in (html,db):
            print(digest(p),p)


if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    parser.add_argument('--baseline',type=Path,default=ROOT/'research-data'/'v22'/'research')
    args=parser.parse_args()
    build(args.baseline,args.output)
