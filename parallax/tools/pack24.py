"""Repack v24 from the exact public v23 ZIP, keeping unchanged compressed streams."""
import copy, hashlib, sys, struct
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_LZMA

ROOT=Path(__file__).resolve().parents[2]
V=ROOT/'parallax'/'v24'
R=ROOT/'research-data'/'v24'
def digest(p):
    with open(p,'rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def pack(base,html,db,out):
    if digest(base)!='f1a9fe5ac8fcb906e59e8f78f1e9acbf782c0e300018e45483eb84035e8c1a47':
        raise ValueError('Expected v23 Sky-research.zip')
    files={'sky.sqlite':db.read_bytes(),'README.md':(R/'README.md').read_bytes(),
           'cosmos/assets/evidence24':(R/'evidence24').read_bytes()}
    for p in V.iterdir():
        if p.is_file() and p.suffix in ('.html','.js','.py'):
            files['cosmos/'+p.name]=p.read_bytes()
    for p in R.iterdir():
        if p.is_file() and p.name not in ('sky.sqlite','RELEASE.json','evidence24'):
            files['v24/'+p.name]=p.read_bytes()
    for p in (R/'figures').iterdir():
        if p.is_file():files['cosmos/figures24/'+p.name]=p.read_bytes()
    for name in ['NOTICE','LICENSE']:
        files['v24/'+name]=(ROOT/name).read_bytes()
    for name in ['build24.py','pack24.py']:
        files['v24/tools/'+name]=(ROOT/'parallax/tools'/name).read_bytes()
    files['v24/SOURCES.md']=(ROOT/'research-data/SOURCES.md').read_bytes()
    files['cosmos/vista/LICENSE.fflate']=(ROOT/'parallax/cosmos/vista/LICENSE.fflate').read_bytes()
    with ZipFile(base) as old, ZipFile(out,'x') as z:
        oldsum=old.read('SHA256SUMS.txt')
        files['v23-previous/SHA256SUMS.txt']=oldsum
        files['v23-previous/README.md']=old.read('README.md')
        files['cosmos/database.py']=old.read('cosmos/database.py').replace(
            b"os.replace('building.sqlite','sky.sqlite')",
            b"import subprocess, sys\nsubprocess.run([sys.executable,'../v24/database24.py','building.sqlite','assets/evidence24','../v24/inventory24'],check=True)\nos.replace('building.sqlite','sky.sqlite')")
        for name in sorted(set(old.namelist())&set(files)):
            if name not in ('sky.sqlite','README.md') and old.read(name)!=files[name]:
                files['v23-previous/'+name]=old.read(name)
        hashes={line[66:]:line[:64] for line in oldsum.decode().splitlines()}
        hashes.pop('Parallax-v23.html')
        hashes['Parallax-v24.html']=digest(html)
        for name,b in files.items():
            hashes[name]=hashlib.sha256(b).hexdigest()
        files['SHA256SUMS.txt']=''.join(h+'  '+n+'\n' for n,h in sorted(hashes.items())).encode()
        # Reuse compressed streams without recompressing v23. Rebuild local and
        # central headers with offsets appropriate for the new ZIP.
        for entry in old.infolist():
            if entry.filename in files: continue
            i=copy.copy(entry)
            old.fp.seek(i.header_offset+26)
            old.fp.seek(sum(struct.unpack('<HH',old.fp.read(4))),1)
            assert not (i.flag_bits&9)
            i.header_offset=z.fp.tell()
            z.fp.write(i.FileHeader(False))
            z.fp.write(old.fp.read(i.compress_size))
            z.filelist.append(i)
            z.NameToInfo[i.filename]=i
            z.start_dir=z.fp.tell()
        for name,b in sorted(files.items()):
            i=ZipInfo(name,(2026,12,19,0,0,0))
            i.create_system=3
            i.external_attr=0o100644<<16
            if len(b)>400:i.compress_type=ZIP_LZMA
            z.writestr(i,b)
    print(digest(out),out,out.stat().st_size)

if __name__=='__main__':
    if len(sys.argv)!=5:
        sys.exit('pack24.py V23_ARCHIVE V24_VIEWER V24_DATABASE NEW_ARCHIVE')
    pack(*map(Path,sys.argv[1:]))
