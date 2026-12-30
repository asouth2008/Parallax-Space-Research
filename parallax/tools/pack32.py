"""Repack v32 from the exact public v31 ZIP, keeping unchanged compressed streams."""
import zlib,lzma,binascii
import copy, hashlib, sys, struct
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_LZMA

ROOT=Path(__file__).resolve().parents[2]
V=ROOT/'parallax'/'v32'
R=ROOT/'research-data'/'v32'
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
    if digest(base)!='c98b27c13b52a0e2bda702b334077b39c71916bc87d1eff0ee073509469a906b':
        raise ValueError('Expected v31 Sky-research.zip')
    files={'sky.sqlite':db.read_bytes(),'README.md':(R/'README.md').read_bytes(),
           'cosmos/assets/evidence32':(R/'evidence32').read_bytes()}
    for p in V.iterdir():
        if p.is_file() and p.suffix in ('.html','.js','.py'):
            files['cosmos/'+p.name]=p.read_bytes()
    for p in R.iterdir():
        if p.is_file() and p.name not in ('sky.sqlite','RELEASE.json','evidence32'):
            files['v32/'+p.name]=p.read_bytes()
    for p in (R/'figures').iterdir():
        if p.is_file():files['cosmos/figures32/'+p.name]=p.read_bytes()
    for name in ['NOTICE','LICENSE']:
        files['v32/'+name]=(ROOT/name).read_bytes()
    for name in ['build32.py','pack32.py']:
        files['v32/tools/'+name]=(ROOT/'parallax/tools'/name).read_bytes()
    files['v32/SOURCES.md']=(ROOT/'research-data/SOURCES.md').read_bytes()
    files['cosmos/vista/LICENSE.fflate']=(ROOT/'parallax/cosmos/vista/LICENSE.fflate').read_bytes()
    # These Markdown files also serve readers of the unpacked research ZIP.
    for name in ['v32/README.md','v32/FIGURES.md','v32/SOURCES.md']:
        files[name]=(files[name].replace(b'(figures/',b'(../cosmos/figures32/')
                     .replace(b'(evidence32)',b'(../cosmos/assets/evidence32)')
                     .replace(b'(../SOURCES.md)',b'(SOURCES.md)')
                     .replace(b'(../parallax/cosmos/',b'(../cosmos/')
                     .replace(b'(RELEASE.json)',b'(../SHA256SUMS.txt)')
                     .replace(b'(../../parallax/Parallax-v32.html)',b'(../../Parallax-v32.html)'))
    files['README.md']=("""# Parallax v32 research archive

Aaron South · December 30, 2026

Keep the separate Parallax-v32.html and Sky-data.zip beside the extracted archive folder. Open the viewer and choose Explore → Waves, Depth, Spin CO or Fields. To rebuild the viewer here, run `cd cosmos && python make.py` after extraction with Python 3.12. This produces Parallax.html in the archive root. The direct project build instructions assume the repository layout.

- [Research ledger and methods](v32/README.md)
- [Findings, echo geometry and registered fields](v32/FIGURES.md)
- [Products, dates and download links](v32/products.csv)
- [Gas](v32/gas32.csv) · [Echo](v32/tiles32.csv) · [Distance](v32/counterparts.csv) · [Rebuild](v32/REBUILD.md)
- [SQLite database](sky.sqlite)
- [All member hashes and two external files](SHA256SUMS.txt)
- [License](v32/LICENSE) · [Notices](v32/NOTICE) · [Data terms](v32/SOURCES.md)
- [Previous ledger](v31/README.md)

""").encode()
    with ZipFile(base) as old, ZipFile(out,'x') as z:
        oldsum=old.read('SHA256SUMS.txt')
        files['v31-previous/SHA256SUMS.txt']=oldsum
        files['v31-previous/README.md']=old.read('README.md')
        files['cosmos/database.py']=old.read('cosmos/database.py').replace(
            b"os.replace('building.sqlite','sky.sqlite')",
            b"import subprocess, sys\nsubprocess.run([sys.executable,'../v32/database32.py','building.sqlite','assets/evidence32','../v32/inventory32'],check=True)\nos.replace('building.sqlite','sky.sqlite')")
        for name in sorted(set(old.namelist())&set(files)):
            if name not in ('sky.sqlite','README.md') and old.read(name)!=files[name]:
                files['v31-previous/'+name]=old.read(name)
        hashes={line[66:]:line[:64] for line in oldsum.decode().splitlines()}
        hashes.pop('Parallax-v31.html')
        hashes['Parallax-v32.html']=digest(html)
        for name,b in files.items():
            hashes[name]=hashlib.sha256(b).hexdigest()
        files['SHA256SUMS.txt']=''.join(h+'  '+n+'\n' for n,h in sorted(hashes.items())).encode()
        # Reuse compressed streams without recompressing v31. Rebuild local and
        # central headers with offsets appropriate for the new ZIP.
        for entry in old.infolist():
            if entry.filename in files: continue
            i=copy.copy(entry)
            # Lossless recoding. Preserve all legacy payloads and compare member hashes.
            if i.filename=='cosmos/raw/jades.fits':
                encoded(z,i,old.read(entry),dict(preset=7|lzma.PRESET_EXTREME,lc=1,lp=3,pb=3))
                continue
            if i.compress_type==0 and i.file_size>512:
                data=old.read(entry)
                if len(zlib.compress(data,6))+64<len(data):
                    z.writestr(i,data,compress_type=8,compresslevel=6)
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
            i=ZipInfo(name,(2026,12,30,0,0,0))
            i.create_system=3
            i.external_attr=0o100644<<16
            if len(b)>400:i.compress_type=ZIP_LZMA
            if name=='sky.sqlite':
                encoded(z,i,b,dict(preset=9|lzma.PRESET_EXTREME))
            else:z.writestr(i,b)
    print(digest(out),out,out.stat().st_size)

if __name__=='__main__':
    if len(sys.argv)!=5:
        sys.exit('pack32.py V31_ARCHIVE V32_VIEWER V32_DATABASE NEW_ARCHIVE')
    pack(*map(Path,sys.argv[1:]))
