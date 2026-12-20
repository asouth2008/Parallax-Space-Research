"""Build the v30 viewer and database in a new directory, using the pinned v29 inputs."""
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
SCI=ROOT/'research-data'/'v30'
PIN='c0506e309a3da542b8d80206f5dc274aa562f2d980962a06b05f499cc1462a60'


def digest(p):
    with open(p,'rb') as f:
        return file_digest(f,'sha256').hexdigest()


def build(source, dest):
    dest.mkdir(parents=True,exist_ok=False)
    with TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        c=tmp/'cosmos'
        shutil.copytree(ROOT/'parallax'/'cosmos',c)
        for p in [*sorted((ROOT/'parallax'/'v23').iterdir()),*sorted((ROOT/'parallax'/'v24').iterdir()),*sorted((ROOT/'parallax'/'v25').iterdir()),*sorted((ROOT/'parallax'/'v26').iterdir()),*sorted((ROOT/'parallax'/'v27').iterdir()),*sorted((ROOT/'parallax'/'v28').iterdir()),*sorted((ROOT/'parallax'/'v29').iterdir()),*sorted((ROOT/'parallax'/'v30').iterdir())]:
            if p.suffix in {'.js','.py','.html'}:
                shutil.copyfile(p,c/p.name)
        db=dest/'sky.sqlite'
        if source.is_file():
            if digest(source)!=PIN:
                raise ValueError('Wrong v29 archive')
            with ZipFile(source) as z:
                for p in z.namelist():
                    if p.startswith(('cosmos/assets/','cosmos/figures24/','cosmos/figures25/','cosmos/figures26/','cosmos/figures27/','cosmos/figures28/','cosmos/figures29/')):
                        z.extract(p,tmp)
                with z.open('sky.sqlite') as src,db.open('xb') as dst:
                    shutil.copyfileobj(src,dst)
        else:
            assets=source/'cosmos'/'assets'
            if not assets.is_dir():assets=source.parent/'v22'/'research'/'cosmos'/'assets'
            shutil.copytree(assets,c/'assets')
            if (source/'cosmos'/'figures29').is_dir():
                shutil.copytree(source/'cosmos'/'figures24',c/'figures24')
                shutil.copytree(source/'cosmos'/'figures25',c/'figures25')
                shutil.copytree(source/'cosmos'/'figures26',c/'figures26')
                shutil.copytree(source/'cosmos'/'figures27',c/'figures27')
                shutil.copytree(source/'cosmos'/'figures28',c/'figures28')
                shutil.copytree(source/'cosmos'/'figures29',c/'figures29')
            else:
                shutil.copytree(source/'figures',c/'figures29')
                shutil.copytree(source.parent/'v28'/'figures',c/'figures28')
                shutil.copyfile(source.parent/'v28'/'evidence28',c/'assets'/'evidence28')
                shutil.copytree(source.parent/'v27'/'figures',c/'figures27')
                shutil.copyfile(source.parent/'v27'/'evidence27',c/'assets'/'evidence27')
                shutil.copytree(source.parent/'v26'/'figures',c/'figures26')
                shutil.copyfile(source.parent/'v26'/'evidence26',c/'assets'/'evidence26')
                shutil.copytree(source.parent/'v25'/'figures',c/'figures25')
                shutil.copyfile(source.parent/'v25'/'evidence25',c/'assets'/'evidence25')
                shutil.copytree(source.parent/'v24'/'figures',c/'figures24')
                shutil.copyfile(source.parent/'v24'/'evidence24',c/'assets'/'evidence24')
                shutil.copyfile(source.parent/'v23'/'evidence23',c/'assets'/'evidence23')
            shutil.copyfile(source/'evidence29' if (source/'evidence29').is_file() else assets/'evidence29',c/'assets'/'evidence29')
            shutil.copyfile(source/'sky.sqlite',db)
        if digest(db)!='a771a742661c3e43a92c30e761820dff1789e46192a4e6a08e22e3b54a64caef':
            raise ValueError('Wrong baseline database')
        shutil.copyfile(SCI/'evidence30',c/'assets'/'evidence30')
        shutil.copytree(SCI/'figures',c/'figures30')
        subprocess.run([sys.executable,'make.py'],cwd=c,check=True)
        html=dest/'Parallax-v30.html'
        shutil.copyfile(tmp/'Parallax.html',html)
        subprocess.run([sys.executable,str(SCI/'database30.py'),str(db),str(SCI/'evidence30'),str(SCI/'inventory30')],check=True)
        with sqlite3.connect(db) as conn:
            print(conn.execute('SELECT count(*) FROM products30').fetchone()[0],'source products')
        for p in (html,db):
            print(digest(p),p)


if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    parser.add_argument('--baseline',type=Path,default=ROOT/'research-data'/'v29')
    args=parser.parse_args()
    build(args.baseline,args.output)
