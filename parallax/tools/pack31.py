"""Repack v31 from the exact public v30 ZIP, keeping unchanged compressed streams."""
import lzma,binascii
import copy, hashlib, sys, struct
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_LZMA

ROOT=Path(__file__).resolve().parents[2]
V=ROOT/'parallax'/'v31'
R=ROOT/'research-data'/'v31'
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
    if digest(base)!='cd9e58c89f40bcda0acebc30c87939ffeea55b8822a8a431d0b3f60df0ddc8da':
        raise ValueError('Expected v30 Sky-research.zip')
    files={'sky.sqlite':db.read_bytes(),'README.md':(R/'README.md').read_bytes(),
           'cosmos/assets/evidence31':(R/'evidence31').read_bytes()}
    for p in V.iterdir():
        if p.is_file() and p.suffix in ('.html','.js','.py'):
            files['cosmos/'+p.name]=p.read_bytes()
    for p in R.iterdir():
        if p.is_file() and p.name not in ('sky.sqlite','RELEASE.json','evidence31'):
            files['v31/'+p.name]=p.read_bytes()
    for p in (R/'figures').iterdir():
        if p.is_file():files['cosmos/figures31/'+p.name]=p.read_bytes()
    for name in ['NOTICE','LICENSE']:
        files['v31/'+name]=(ROOT/name).read_bytes()
    for name in ['build31.py','pack31.py']:
        files['v31/tools/'+name]=(ROOT/'parallax/tools'/name).read_bytes()
    files['v31/SOURCES.md']=(ROOT/'research-data/SOURCES.md').read_bytes()
    files['cosmos/vista/LICENSE.fflate']=(ROOT/'parallax/cosmos/vista/LICENSE.fflate').read_bytes()
    # These Markdown files also serve readers of the unpacked research ZIP.
    for name in ['v31/README.md','v31/FIGURES.md','v31/SOURCES.md']:
        files[name]=(files[name].replace(b'(figures/',b'(../cosmos/figures31/')
                     .replace(b'(evidence31)',b'(../cosmos/assets/evidence31)')
                     .replace(b'(../SOURCES.md)',b'(SOURCES.md)')
                     .replace(b'(../parallax/cosmos/',b'(../cosmos/')
                     .replace(b'(RELEASE.json)',b'(../SHA256SUMS.txt)')
                     .replace(b'(../../parallax/Parallax-v31.html)',b'(../../Parallax-v31.html)'))
    files['README.md']=("""# Parallax v31 research archive

Aaron South · December 29, 2026

Keep the separate Parallax-v31.html and Sky-data.zip beside the extracted archive folder. Open the viewer and choose Explore → Echo, M51, Returns or Deep. To rebuild the viewer here, run `cd cosmos && python make.py` after extraction with Python 3.12. This produces Parallax.html in the archive root. The direct project build instructions assume the repository layout.

- [Research ledger and methods](v31/README.md)
- [Findings, echo geometry and registered fields](v31/FIGURES.md)
- [Products, dates and download links](v31/products.csv)
- [Gas](v31/mline.csv) · [Echo](v31/echo.csv) · [Motion](v31/forecast.csv) · [Rebuild](v31/REBUILD.md)
- [SQLite database](sky.sqlite)
- [All member hashes and two external files](SHA256SUMS.txt)
- [License](v31/LICENSE) · [Notices](v31/NOTICE) · [Data terms](v31/SOURCES.md)
- [Previous ledger](v30/README.md)

""").encode()
    with ZipFile(base) as old, ZipFile(out,'x') as z:
        oldsum=old.read('SHA256SUMS.txt')
        files['v30-previous/SHA256SUMS.txt']=oldsum
        files['v30-previous/README.md']=old.read('README.md')
        files['cosmos/database.py']=old.read('cosmos/database.py').replace(
            b"os.replace('building.sqlite','sky.sqlite')",
            b"import subprocess, sys\nsubprocess.run([sys.executable,'../v31/database31.py','building.sqlite','assets/evidence31','../v31/inventory31'],check=True)\nos.replace('building.sqlite','sky.sqlite')")
        for name in sorted(set(old.namelist())&set(files)):
            if name not in ('sky.sqlite','README.md') and old.read(name)!=files[name]:
                files['v30-previous/'+name]=old.read(name)
        hashes={line[66:]:line[:64] for line in oldsum.decode().splitlines()}
        hashes.pop('Parallax-v30.html')
        hashes['Parallax-v31.html']=digest(html)
        for name,b in files.items():
            hashes[name]=hashlib.sha256(b).hexdigest()
        files['SHA256SUMS.txt']=''.join(h+'  '+n+'\n' for n,h in sorted(hashes.items())).encode()
        # Reuse compressed streams without recompressing v30. Rebuild local and
        # central headers with offsets appropriate for the new ZIP.
        for entry in old.infolist():
            if entry.filename in files: continue
            i=copy.copy(entry)
            # Recode three stored images without changing any payload bytes.
            if i.filename in ('cosmos/raw/abell.jpg','cosmos/raw/webb.jpg','cosmos/motion/2024.jpg'):
                encoded(z,i,old.read(entry),dict(preset=7|lzma.PRESET_EXTREME,pb=0))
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
            i=ZipInfo(name,(2026,12,29,0,0,0))
            i.create_system=3
            i.external_attr=0o100644<<16
            if len(b)>400:i.compress_type=ZIP_LZMA
            if name=='sky.sqlite':
                encoded(z,i,b,dict(preset=9|lzma.PRESET_EXTREME))
            else:z.writestr(i,b)
    print(digest(out),out,out.stat().st_size)

if __name__=='__main__':
    if len(sys.argv)!=5:
        sys.exit('pack31.py V30_ARCHIVE V31_VIEWER V31_DATABASE NEW_ARCHIVE')
    pack(*map(Path,sys.argv[1:]))
