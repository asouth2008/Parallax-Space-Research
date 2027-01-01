"""Build the v33 viewer and database in a new directory, using the pinned v32 inputs."""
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
SCI=ROOT/'research-data'/'v33'
PIN='ff76e2f2a1f0bdca8bd41f373373621b29603af8d5ea49e04b9fcd9d8bd58f77'


def digest(p):
    with open(p,'rb') as f:
        return file_digest(f,'sha256').hexdigest()


def build(source, dest):
    dest.mkdir(parents=True,exist_ok=False)
    with TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        c=tmp/'cosmos'
        shutil.copytree(ROOT/'parallax'/'cosmos',c)
        for p in [*sorted((ROOT/'parallax'/'v23').iterdir()),*sorted((ROOT/'parallax'/'v24').iterdir()),*sorted((ROOT/'parallax'/'v25').iterdir()),*sorted((ROOT/'parallax'/'v26').iterdir()),*sorted((ROOT/'parallax'/'v27').iterdir()),*sorted((ROOT/'parallax'/'v28').iterdir()),*sorted((ROOT/'parallax'/'v29').iterdir()),*sorted((ROOT/'parallax'/'v30').iterdir()),*sorted((ROOT/'parallax'/'v31').iterdir()),*sorted((ROOT/'parallax'/'v32').iterdir()),*sorted((ROOT/'parallax'/'v33').iterdir())]:
            if p.suffix in {'.js','.py','.html'}:
                shutil.copyfile(p,c/p.name)
        db=dest/'sky.sqlite'
        if source.is_file():
            if digest(source)!=PIN:
                raise ValueError('Wrong v32 archive')
            with ZipFile(source) as z:
                for p in z.namelist():
                    if p.startswith(('cosmos/assets/','cosmos/figures24/','cosmos/figures25/','cosmos/figures26/','cosmos/figures27/','cosmos/figures28/','cosmos/figures29/','cosmos/figures30/','cosmos/figures31/','cosmos/figures32/')):
                        z.extract(p,tmp)
                with z.open('sky.sqlite') as src,db.open('xb') as dst:
                    shutil.copyfileobj(src,dst)
        else:
            assets=source/'cosmos'/'assets'
            if not assets.is_dir():assets=source.parent/'v22'/'research'/'cosmos'/'assets'
            shutil.copytree(assets,c/'assets')
            if (source/'cosmos'/'figures32').is_dir():
                shutil.copytree(source/'cosmos'/'figures32',c/'figures32')
                shutil.copytree(source/'cosmos'/'figures31',c/'figures31')
                shutil.copytree(source/'cosmos'/'figures30',c/'figures30')
                shutil.copytree(source/'cosmos'/'figures24',c/'figures24')
                shutil.copytree(source/'cosmos'/'figures25',c/'figures25')
                shutil.copytree(source/'cosmos'/'figures26',c/'figures26')
                shutil.copytree(source/'cosmos'/'figures27',c/'figures27')
                shutil.copytree(source/'cosmos'/'figures28',c/'figures28')
                shutil.copytree(source/'cosmos'/'figures29',c/'figures29')
            else:
                shutil.copytree(source/'figures',c/'figures32')
                shutil.copytree(source.parent/'v31'/'figures',c/'figures31')
                shutil.copyfile(source.parent/'v31'/'evidence31',c/'assets'/'evidence31')
                shutil.copytree(source.parent/'v30'/'figures',c/'figures30')
                shutil.copyfile(source.parent/'v30'/'evidence30',c/'assets'/'evidence30')
                shutil.copytree(source.parent/'v29'/'figures',c/'figures29')
                shutil.copyfile(source.parent/'v29'/'evidence29',c/'assets'/'evidence29')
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
            shutil.copyfile(source/'evidence32' if (source/'evidence32').is_file() else assets/'evidence32',c/'assets'/'evidence32')
            if (source/'sky.sqlite').is_file():
                shutil.copyfile(source/'sky.sqlite',db)
            else:
                subprocess.run([sys.executable,str(source/'join32.py'),str(db)],check=True)
        if digest(db)!='5c2a77de328c3ddb8f83e05846ba642617a5fadcd5ec1699d1e8eab9c4579cc8':
            raise ValueError('Wrong baseline database')
        shutil.copyfile(SCI/'evidence33',c/'assets'/'evidence33')
        shutil.copytree(SCI/'figures',c/'figures33')
        subprocess.run([sys.executable,'make.py'],cwd=c,check=True)
        html=dest/'Parallax-v33.html'
        shutil.copyfile(tmp/'Parallax.html',html)
        subprocess.run([sys.executable,str(SCI/'database33.py'),str(db),str(SCI/'evidence33'),str(SCI/'inventory33')],check=True)
        with sqlite3.connect(db) as conn:
            print(conn.execute('SELECT count(*) FROM products33').fetchone()[0],'source products')
        for p in (html,db):
            print(digest(p),p)


if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    parser.add_argument('--baseline',type=Path,default=ROOT/'research-data'/'v32')
    args=parser.parse_args()
    build(args.baseline,args.output)
