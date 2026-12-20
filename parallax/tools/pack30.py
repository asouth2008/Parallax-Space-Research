"""Repack v30 from the exact public v29 ZIP, keeping unchanged compressed streams."""
import lzma,binascii
import copy, hashlib, sys, struct
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_LZMA

ROOT=Path(__file__).resolve().parents[2]
V=ROOT/'parallax'/'v30'
R=ROOT/'research-data'/'v30'
def digest(p):
    with open(p,'rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()

def encoded(z,i,data,settings):
    # Standard ZIP method 14, end-of-stream marker. Preserve uncompressed payloads.
    flt=dict(id=lzma.FILTER_LZMA1,**settings)
    props=lzma._encode_filter_properties(flt)
    body=struct.pack('<BBH',9,4,len(props))+props+lzma.compress(data,format=lzma.FORMAT_RAW,filters=[flt])
    i.compress_type=ZIP_LZMA
    i.flag_bits=2
    i.file_size=len(data)
    i.compress_size=len(body)
    i.CRC=binascii.crc32(data)
    i.header_offset=z.fp.tell()
    z.fp.write(i.FileHeader(False))
    z.fp.write(body)
    z.filelist.append(i)
    z.NameToInfo[i.filename]=i
    z.start_dir=z.fp.tell()

def pack(base,html,db,out):
    if digest(base)!='c0506e309a3da542b8d80206f5dc274aa562f2d980962a06b05f499cc1462a60':
        raise ValueError('Expected v29 Sky-research.zip')
    files={'sky.sqlite':db.read_bytes(),'README.md':(R/'README.md').read_bytes(),
           'cosmos/assets/evidence30':(R/'evidence30').read_bytes()}
    for p in V.iterdir():
        if p.is_file() and p.suffix in ('.html','.js','.py'):
            files['cosmos/'+p.name]=p.read_bytes()
    for p in R.iterdir():
        if p.is_file() and p.name not in ('sky.sqlite','RELEASE.json','evidence30'):
            files['v30/'+p.name]=p.read_bytes()
    for p in (R/'figures').iterdir():
        if p.is_file():files['cosmos/figures30/'+p.name]=p.read_bytes()
    for name in ['NOTICE','LICENSE']:
        files['v30/'+name]=(ROOT/name).read_bytes()
    for name in ['build30.py','pack30.py']:
        files['v30/tools/'+name]=(ROOT/'parallax/tools'/name).read_bytes()
    files['v30/SOURCES.md']=(ROOT/'research-data/SOURCES.md').read_bytes()
    files['cosmos/vista/LICENSE.fflate']=(ROOT/'parallax/cosmos/vista/LICENSE.fflate').read_bytes()
    # These Markdown files also serve readers of the unpacked research ZIP.
    for name in ['v30/README.md','v30/FIGURES.md','v30/SOURCES.md']:
        files[name]=(files[name].replace(b'(figures/',b'(../cosmos/figures30/')
                     .replace(b'(evidence30)',b'(../cosmos/assets/evidence30)')
                     .replace(b'(../SOURCES.md)',b'(SOURCES.md)')
                     .replace(b'(../parallax/cosmos/',b'(../cosmos/')
                     .replace(b'(RELEASE.json)',b'(../SHA256SUMS.txt)')
                     .replace(b'(../../parallax/Parallax-v30.html)',b'(../../Parallax-v30.html)'))
    files['README.md']=("""# Parallax v30 research archive

Aaron South · December 20, 2026

Keep the separate Parallax-v30.html and Sky-data.zip beside the extracted archive folder. Open the viewer and choose Explore → Gas or Lens. To rebuild the viewer here, run `cd cosmos && python make.py` after extraction with Python 3.12. This produces Parallax.html in the archive root. The direct project build instructions assume the repository layout.

- [Research ledger and methods](v30/README.md)
- [Findings, M51, J1331 and comparison images](v30/FIGURES.md)
- [Products, dates and download links](v30/products.csv)
- [Gas](v30/sightlines.csv) · [Lens](v30/rays.csv) · [Motion](v30/slit.csv) · [Rebuild](v30/REBUILD.md)
- [SQLite database](sky.sqlite)
- [All member hashes and two external files](SHA256SUMS.txt)
- [License](v30/LICENSE) · [Notices](v30/NOTICE) · [Data terms](v30/SOURCES.md)
- [Previous ledger](v29/README.md)

""").encode()
    with ZipFile(base) as old, ZipFile(out,'x') as z:
        oldsum=old.read('SHA256SUMS.txt')
        files['v29-previous/SHA256SUMS.txt']=oldsum
        files['v29-previous/README.md']=old.read('README.md')
        files['cosmos/database.py']=old.read('cosmos/database.py').replace(
            b"os.replace('building.sqlite','sky.sqlite')",
            b"import subprocess, sys\nsubprocess.run([sys.executable,'../v30/database30.py','building.sqlite','assets/evidence30','../v30/inventory30'],check=True)\nos.replace('building.sqlite','sky.sqlite')")
        for name in sorted(set(old.namelist())&set(files)):
            if name not in ('sky.sqlite','README.md') and old.read(name)!=files[name]:
                files['v29-previous/'+name]=old.read(name)
        hashes={line[66:]:line[:64] for line in oldsum.decode().splitlines()}
        hashes.pop('Parallax-v29.html')
        hashes['Parallax-v30.html']=digest(html)
        for name,b in files.items():
            hashes[name]=hashlib.sha256(b).hexdigest()
        files['SHA256SUMS.txt']=''.join(h+'  '+n+'\n' for n,h in sorted(hashes.items())).encode()
        # Reuse compressed streams without recompressing v29. Rebuild local and
        # central headers with offsets appropriate for the new ZIP.
        for entry in old.infolist():
            if entry.filename in files: continue
            i=copy.copy(entry)
            # Recode selected large catalog streams with byte-position context.
            if i.filename.startswith('log/catalogs/') and i.file_size<7600000:
                encoded(z,i,old.read(entry),dict(preset=7,lc=1,lp=3,pb=3))
                continue
            if (i.compress_type==8 and 7500<=i.file_size<=6000000
                    and not i.filename.endswith(('.jpg','.jpeg','.png','.shuf','.xz'))):
                b=old.read(entry)
                if i.compress_size-len(lzma.compress(b,format=lzma.FORMAT_ALONE))>355:
                    z.writestr(i,b,compress_type=ZIP_LZMA)
                    continue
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
            i=ZipInfo(name,(2026,12,20,0,0,0))
            i.create_system=3
            i.external_attr=0o100644<<16
            if len(b)>400:i.compress_type=ZIP_LZMA
            if name=='sky.sqlite':
                encoded(z,i,b,dict(preset=8))
            else:z.writestr(i,b)
    print(digest(out),out,out.stat().st_size)

if __name__=='__main__':
    if len(sys.argv)!=5:
        sys.exit('pack30.py V29_ARCHIVE V30_VIEWER V30_DATABASE NEW_ARCHIVE')
    pack(*map(Path,sys.argv[1:]))
