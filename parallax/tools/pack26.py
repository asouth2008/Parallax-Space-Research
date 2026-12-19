"""Repack v26 from the exact public v25 ZIP, keeping unchanged compressed streams."""
import lzma,binascii
import copy, hashlib, sys, struct
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_LZMA

ROOT=Path(__file__).resolve().parents[2]
V=ROOT/'parallax'/'v26'
R=ROOT/'research-data'/'v26'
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
    if digest(base)!='114527bd2d1b044155e270674ece6b4ae30bda84d5f9937cb3ee0bdb5940eed7':
        raise ValueError('Expected v25 Sky-research.zip')
    files={'sky.sqlite':db.read_bytes(),'README.md':(R/'README.md').read_bytes(),
           'cosmos/assets/evidence26':(R/'evidence26').read_bytes()}
    for p in V.iterdir():
        if p.is_file() and p.suffix in ('.html','.js','.py'):
            files['cosmos/'+p.name]=p.read_bytes()
    for p in R.iterdir():
        if p.is_file() and p.name not in ('sky.sqlite','RELEASE.json','evidence26'):
            files['v26/'+p.name]=p.read_bytes()
    for p in (R/'figures').iterdir():
        if p.is_file():files['cosmos/figures26/'+p.name]=p.read_bytes()
    for name in ['NOTICE','LICENSE']:
        files['v26/'+name]=(ROOT/name).read_bytes()
    for name in ['build26.py','pack26.py']:
        files['v26/tools/'+name]=(ROOT/'parallax/tools'/name).read_bytes()
    files['v26/SOURCES.md']=(ROOT/'research-data/SOURCES.md').read_bytes()
    files['cosmos/vista/LICENSE.fflate']=(ROOT/'parallax/cosmos/vista/LICENSE.fflate').read_bytes()
    # These Markdown files also serve readers of the unpacked research ZIP.
    for name in ['v26/README.md','v26/FIGURES.md','v26/SOURCES.md']:
        files[name]=(files[name].replace(b'(figures/',b'(../cosmos/figures26/')
                     .replace(b'(evidence26)',b'(../cosmos/assets/evidence26)')
                     .replace(b'(../SOURCES.md)',b'(SOURCES.md)')
                     .replace(b'(../parallax/cosmos/',b'(../cosmos/')
                     .replace(b'(RELEASE.json)',b'(../SHA256SUMS.txt)')
                     .replace(b'(../../parallax/Parallax-v26.html)',b'(../../Parallax-v26.html)'))
    files['README.md']=("""# Parallax v26 research archive

Aaron South · December 19, 2026

Keep the separate Parallax-v26.html and Sky-data.zip beside the extracted archive folder. Open the viewer and choose Field research. To rebuild the viewer here, run `cd cosmos && python make.py` after extraction with Python 3.12. This produces Parallax.html in the archive root. The direct project build instructions assume the repository layout.

- [Research ledger and methods](v26/README.md)
- [Findings, comparison images and spectra](v26/FIGURES.md)
- [Products, dates and download links](v26/products.csv)
- [IFU extractions](v26/apertures.csv) · [Roman fields](v26/placements.csv) · [Webb colors](v26/cmd.csv)
- [SQLite database](sky.sqlite)
- [All member hashes and two external files](SHA256SUMS.txt)
- [License](v26/LICENSE) · [Notices](v26/NOTICE) · [Data terms](v26/SOURCES.md)
- [Previous ledger](v25/README.md)

""").encode()
    with ZipFile(base) as old, ZipFile(out,'x') as z:
        oldsum=old.read('SHA256SUMS.txt')
        files['v25-previous/SHA256SUMS.txt']=oldsum
        files['v25-previous/README.md']=old.read('README.md')
        files['cosmos/database.py']=old.read('cosmos/database.py').replace(
            b"os.replace('building.sqlite','sky.sqlite')",
            b"import subprocess, sys\nsubprocess.run([sys.executable,'../v26/database26.py','building.sqlite','assets/evidence26','../v26/inventory26'],check=True)\nos.replace('building.sqlite','sky.sqlite')")
        for name in sorted(set(old.namelist())&set(files)):
            if name not in ('sky.sqlite','README.md') and old.read(name)!=files[name]:
                files['v25-previous/'+name]=old.read(name)
        hashes={line[66:]:line[:64] for line in oldsum.decode().splitlines()}
        hashes.pop('Parallax-v25.html')
        hashes['Parallax-v26.html']=digest(html)
        for name,b in files.items():
            hashes[name]=hashlib.sha256(b).hexdigest()
        files['SHA256SUMS.txt']=''.join(h+'  '+n+'\n' for n,h in sorted(hashes.items())).encode()
        # Reuse compressed streams without recompressing v25. Rebuild local and
        # central headers with offsets appropriate for the new ZIP.
        for entry in old.infolist():
            if entry.filename in files: continue
            i=copy.copy(entry)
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
        sys.exit('pack26.py V25_ARCHIVE V26_VIEWER V26_DATABASE NEW_ARCHIVE')
    pack(*map(Path,sys.argv[1:]))
