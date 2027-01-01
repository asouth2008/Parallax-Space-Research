"""Repack v33 from the exact public v32 ZIP, keeping unchanged compressed streams."""
import zlib,lzma,binascii
import copy, hashlib, sys, struct
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_LZMA

ROOT=Path(__file__).resolve().parents[2]
V=ROOT/'parallax'/'v33'
R=ROOT/'research-data'/'v33'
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
    if digest(base)!='ff76e2f2a1f0bdca8bd41f373373621b29603af8d5ea49e04b9fcd9d8bd58f77':
        raise ValueError('Expected v32 Sky-research.zip')
    files={'sky.sqlite':db.read_bytes(),'README.md':(R/'README.md').read_bytes(),
           'cosmos/assets/evidence33':(R/'evidence33').read_bytes()}
    for p in V.iterdir():
        if p.is_file() and p.suffix in ('.html','.js','.py'):
            files['cosmos/'+p.name]=p.read_bytes()
    for p in R.iterdir():
        if p.is_file() and p.name not in ('sky.sqlite','RELEASE.json','evidence33'):
            files['v33/'+p.name]=p.read_bytes()
    for p in (R/'figures').iterdir():
        if p.is_file():files['cosmos/figures33/'+p.name]=p.read_bytes()
    for name in ['NOTICE','LICENSE']:
        files['v33/'+name]=(ROOT/name).read_bytes()
    for name in ['build33.py','pack33.py']:
        files['v33/tools/'+name]=(ROOT/'parallax/tools'/name).read_bytes()
    files['v33/SOURCES.md']=(ROOT/'research-data/SOURCES.md').read_bytes()
    files['cosmos/vista/LICENSE.fflate']=(ROOT/'parallax/cosmos/vista/LICENSE.fflate').read_bytes()
    # These Markdown files also serve readers of the unpacked research ZIP.
    for name in ['v33/README.md','v33/FIGURES.md','v33/SOURCES.md']:
        files[name]=(files[name].replace(b'(figures/',b'(../cosmos/figures33/')
                     .replace(b'(evidence33)',b'(../cosmos/assets/evidence33)')
                     .replace(b'(../SOURCES.md)',b'(SOURCES.md)')
                     .replace(b'(../parallax/cosmos/',b'(../cosmos/')
                     .replace(b'(RELEASE.json)',b'(../SHA256SUMS.txt)')
                     .replace(b'(../../parallax/Parallax-v33.html)',b'(../../Parallax-v33.html)'))
    files['README.md']=("""# Parallax v33 research archive

Aaron South · January 1, 2027

Keep the separate Parallax-v33.html and Sky-data.zip beside the extracted archive folder. Open the viewer and choose Explore → Paths, Dragon, Rim or Pulse. To rebuild the viewer here, run `cd cosmos && python make.py` after extraction with Python 3.12. This produces Parallax.html in the archive root. The direct project build instructions assume the repository layout.

- [Research ledger and methods](v33/README.md)
- [Findings, lens clocks and registered fields](v33/FIGURES.md)
- [Products, dates and download links](v33/products.csv)
- [Image positions](v33/sight.csv) · [Rim tests](v33/rim.csv) · [Independent time window](v33/series.csv) · [Rebuild](v33/REBUILD.md)
- [SQLite database](sky.sqlite)
- [All member hashes and two external files](SHA256SUMS.txt)
- [License](v33/LICENSE) · [Notices](v33/NOTICE) · [Data terms](v33/SOURCES.md)
- [Previous ledger](v32/README.md)

""").encode()
    with ZipFile(base) as old, ZipFile(out,'x') as z:
        oldsum=old.read('SHA256SUMS.txt')
        files['v32-previous/SHA256SUMS.txt']=oldsum
        files['v32-previous/README.md']=old.read('README.md')
        files['cosmos/database.py']=old.read('cosmos/database.py').replace(
            b"os.replace('building.sqlite','sky.sqlite')",
            b"import subprocess, sys\nsubprocess.run([sys.executable,'../v33/database33.py','building.sqlite','assets/evidence33','../v33/inventory33'],check=True)\nos.replace('building.sqlite','sky.sqlite')")
        for name in sorted(set(old.namelist())&set(files)):
            if name not in ('sky.sqlite','README.md') and old.read(name)!=files[name]:
                files['v32-previous/'+name]=old.read(name)
        hashes={line[66:]:line[:64] for line in oldsum.decode().splitlines()}
        hashes.pop('Parallax-v32.html')
        hashes['Parallax-v33.html']=digest(html)
        for name,b in files.items():
            hashes[name]=hashlib.sha256(b).hexdigest()
        files['SHA256SUMS.txt']=''.join(h+'  '+n+'\n' for n,h in sorted(hashes.items())).encode()
        # Reuse compressed streams without recompressing v32. Rebuild local and
        # central headers with offsets appropriate for the new ZIP.
        for entry in old.infolist():
            if entry.filename in files: continue
            i=copy.copy(entry)
            # Losslessly repack selected v32 members to keep the cumulative archive portable.
            if i.filename.endswith('.fits.delta') or i.filename in ('cosmos/records/wfi_catalog.csv','cosmos/motion/nss_two_body_orbit.csv','cosmos/union/lmc.csv','cosmos/records/nearby_audit.csv'):
                z.writestr(i,old.read(entry),compress_type=12,compresslevel=9)
                continue
            if i.filename in (R/'recode.txt').read_text().splitlines():
                encoded(z,i,old.read(entry),dict(preset=6|lzma.PRESET_EXTREME))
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
            i=ZipInfo(name,(2027,1,1,0,0,0))
            i.create_system=3
            i.external_attr=0o100644<<16
            if len(b)>400:i.compress_type=ZIP_LZMA
            if name=='sky.sqlite':
                encoded(z,i,b,dict(preset=9|lzma.PRESET_EXTREME))
            else:z.writestr(i,b)
    print(digest(out),out,out.stat().st_size)

if __name__=='__main__':
    if len(sys.argv)!=5:
        sys.exit('pack33.py V32_ARCHIVE V33_VIEWER V33_DATABASE NEW_ARCHIVE')
    pack(*map(Path,sys.argv[1:]))
