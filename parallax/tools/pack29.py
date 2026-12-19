"""Repack v29 from the exact public v28 ZIP, keeping unchanged compressed streams."""
import lzma,binascii
import copy, hashlib, sys, struct
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_LZMA

ROOT=Path(__file__).resolve().parents[2]
V=ROOT/'parallax'/'v29'
R=ROOT/'research-data'/'v29'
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
    if digest(base)!='105a880e8de7ca6149f4295bf83679dd251b48bd0f366b0386f4befdd2061733':
        raise ValueError('Expected v28 Sky-research.zip')
    files={'sky.sqlite':db.read_bytes(),'README.md':(R/'README.md').read_bytes(),
           'cosmos/assets/evidence29':(R/'evidence29').read_bytes()}
    for p in V.iterdir():
        if p.is_file() and p.suffix in ('.html','.js','.py'):
            files['cosmos/'+p.name]=p.read_bytes()
    for p in R.iterdir():
        if p.is_file() and p.name not in ('sky.sqlite','RELEASE.json','evidence29'):
            files['v29/'+p.name]=p.read_bytes()
    for p in (R/'figures').iterdir():
        if p.is_file():files['cosmos/figures29/'+p.name]=p.read_bytes()
    for name in ['NOTICE','LICENSE']:
        files['v29/'+name]=(ROOT/name).read_bytes()
    for name in ['build29.py','pack29.py']:
        files['v29/tools/'+name]=(ROOT/'parallax/tools'/name).read_bytes()
    files['v29/SOURCES.md']=(ROOT/'research-data/SOURCES.md').read_bytes()
    files['cosmos/vista/LICENSE.fflate']=(ROOT/'parallax/cosmos/vista/LICENSE.fflate').read_bytes()
    # These Markdown files also serve readers of the unpacked research ZIP.
    for name in ['v29/README.md','v29/FIGURES.md','v29/SOURCES.md']:
        files[name]=(files[name].replace(b'(figures/',b'(../cosmos/figures29/')
                     .replace(b'(evidence29)',b'(../cosmos/assets/evidence29)')
                     .replace(b'(../SOURCES.md)',b'(SOURCES.md)')
                     .replace(b'(../parallax/cosmos/',b'(../cosmos/')
                     .replace(b'(RELEASE.json)',b'(../SHA256SUMS.txt)')
                     .replace(b'(../../parallax/Parallax-v29.html)',b'(../../Parallax-v29.html)'))
    files['README.md']=("""# Parallax v29 research archive

Aaron South · December 19, 2026

Keep the separate Parallax-v29.html and Sky-data.zip beside the extracted archive folder. Open the viewer and choose Explore → M31. To rebuild the viewer here, run `cd cosmos && python make.py` after extraction with Python 3.12. This produces Parallax.html in the archive root. The direct project build instructions assume the repository layout.

- [Research ledger and methods](v29/README.md)
- [Findings, velocity field and comparison images](v29/FIGURES.md)
- [Products, dates and download links](v29/products.csv)
- [Velocity field](v29/tracers.csv) · [Gravity](v29/forces.csv) · [Clock](v29/phase.csv) · [Rebuild](v29/REBUILD.md)
- [SQLite database](sky.sqlite)
- [All member hashes and two external files](SHA256SUMS.txt)
- [License](v29/LICENSE) · [Notices](v29/NOTICE) · [Data terms](v29/SOURCES.md)
- [Previous ledger](v28/README.md)

""").encode()
    with ZipFile(base) as old, ZipFile(out,'x') as z:
        oldsum=old.read('SHA256SUMS.txt')
        files['v28-previous/SHA256SUMS.txt']=oldsum
        files['v28-previous/README.md']=old.read('README.md')
        files['cosmos/database.py']=old.read('cosmos/database.py').replace(
            b"os.replace('building.sqlite','sky.sqlite')",
            b"import subprocess, sys\nsubprocess.run([sys.executable,'../v29/database29.py','building.sqlite','assets/evidence29','../v29/inventory29'],check=True)\nos.replace('building.sqlite','sky.sqlite')")
        for name in sorted(set(old.namelist())&set(files)):
            if name not in ('sky.sqlite','README.md') and old.read(name)!=files[name]:
                files['v28-previous/'+name]=old.read(name)
        hashes={line[66:]:line[:64] for line in oldsum.decode().splitlines()}
        hashes.pop('Parallax-v28.html')
        hashes['Parallax-v29.html']=digest(html)
        for name,b in files.items():
            hashes[name]=hashlib.sha256(b).hexdigest()
        files['SHA256SUMS.txt']=''.join(h+'  '+n+'\n' for n,h in sorted(hashes.items())).encode()
        # Reuse compressed streams without recompressing v28. Rebuild local and
        # central headers with offsets appropriate for the new ZIP.
        for entry in old.infolist():
            if entry.filename in files: continue
            i=copy.copy(entry)
            # Recode selected large catalog streams with byte-position context.
            if i.filename.startswith('log/catalogs/') and 7600000<=i.file_size<16000000:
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
            i=ZipInfo(name,(2026,12,19,0,0,0))
            i.create_system=3
            i.external_attr=0o100644<<16
            if len(b)>400:i.compress_type=ZIP_LZMA
            if name=='sky.sqlite':
                encoded(z,i,b,dict(preset=8))
            else:z.writestr(i,b)
    print(digest(out),out,out.stat().st_size)

if __name__=='__main__':
    if len(sys.argv)!=5:
        sys.exit('pack29.py V28_ARCHIVE V29_VIEWER V29_DATABASE NEW_ARCHIVE')
    pack(*map(Path,sys.argv[1:]))
