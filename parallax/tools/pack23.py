"""Repack v23 from the exact public v22 ZIP, keeping unchanged compressed streams."""
import copy, hashlib, sys, struct
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_LZMA

ROOT=Path(__file__).resolve().parents[2]
V=ROOT/'parallax'/'v23'
R=ROOT/'research-data'/'v23'
def digest(p):
    with open(p,'rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def pack(base,html,db,out):
    if digest(base)!='6ed7c5817ed911aae00f7a10b8cfc9400c1159802be7b584bc4a97254a4dbd18':
        raise ValueError('Expected v22 Sky-research.zip')
    files={'sky.sqlite':db.read_bytes(),'README.md':(R/'README.md').read_bytes(),
           'cosmos/assets/evidence23':(R/'evidence23').read_bytes()}
    for p in V.iterdir():
        if p.is_file() and p.suffix in ('.html','.js','.py'):
            files['cosmos/'+p.name]=p.read_bytes()
    for p in R.iterdir():
        if p.is_file() and (p.suffix in ('.py','.sh','.csv','.md') or p.name=='context23.json'):
            files['v23/'+p.name]=p.read_bytes()
    for name in ['NOTICE','LICENSE']:
        files['v23/'+name]=(ROOT/name).read_bytes()
    for name in ['build23.py','pack23.py']:
        files['v23/tools/'+name]=(ROOT/'parallax/tools'/name).read_bytes()
    files['v23/SOURCES.md']=(ROOT/'research-data/SOURCES.md').read_bytes()
    files['cosmos/vista/LICENSE.fflate']=(ROOT/'parallax/cosmos/vista/LICENSE.fflate').read_bytes()
    with ZipFile(base) as old, ZipFile(out,'x') as z:
        oldsum=old.read('SHA256SUMS.txt')
        files['v22/SHA256SUMS.txt']=oldsum
        files['v22/README.md']=old.read('README.md')
        files['cosmos/database.py']=old.read('cosmos/database.py').replace(
            b"os.replace('building.sqlite','sky.sqlite')",
            b"import subprocess, sys\nsubprocess.run([sys.executable,'../v23/database23.py','building.sqlite','assets/evidence23'],check=True)\nos.replace('building.sqlite','sky.sqlite')")
        for name in sorted(set(old.namelist())&set(files)):
            if name not in ('sky.sqlite','README.md'):
                files['v22/'+name]=old.read(name)
        hashes={line[66:]:line[:64] for line in oldsum.decode().splitlines()}
        hashes.pop('Parallax.html')
        hashes['Parallax-v23.html']=digest(html)
        for name,b in files.items():
            hashes[name]=hashlib.sha256(b).hexdigest()
        files['SHA256SUMS.txt']=''.join(h+'  '+n+'\n' for n,h in sorted(hashes.items())).encode()
        # Reuse compressed streams without recompressing v22. Rebuild local and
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
            if len(b)>48000:i.compress_type=ZIP_LZMA
            z.writestr(i,b)
    print(digest(out),out,out.stat().st_size)

if __name__=='__main__':
    if len(sys.argv)!=5:
        sys.exit('pack23.py V22_ARCHIVE V23_VIEWER V23_DATABASE NEW_ARCHIVE')
    pack(*map(Path,sys.argv[1:]))
