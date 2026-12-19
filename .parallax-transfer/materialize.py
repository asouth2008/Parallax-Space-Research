"""Assemble only verified Parallax v22 publication assets."""

import gzip
import hashlib
import json
from pathlib import Path, PurePosixPath
import shutil
import sqlite3
import stat
import sys
import zipfile

staging = Path(".parallax-transfer").resolve()
dest = Path(sys.argv[1])
tree = dest / "tree"
tree.mkdir(parents=True)
phase = (staging / "READY").read_text().strip()
manifest = json.loads((staging / "manifest.json").read_text())
if phase not in {"viewer", "complete"}:
    raise SystemExit("Unrecognized publication phase.")


def digest(path):
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def materialize(name, output):
    row = manifest[name]
    output.parent.mkdir(parents=True, exist_ok=True)
    gathered = dest / "transport" / name
    gathered.parent.mkdir(parents=True, exist_ok=True)
    with gathered.open("xb") as target:
        for part in row["parts"]:
            src = Path(part["path"]).resolve()
            if src.parent != staging / "assets" or src.stat().st_size != part["size"]:
                raise ValueError(f"Invalid upload part: {src.name}")
            if digest(src) != part["sha256"]:
                raise ValueError(f"Upload part hash mismatch: {src.name}")
            with src.open("rb") as handle:
                shutil.copyfileobj(handle, target)
    if digest(gathered) != row["transport_sha256"]:
        raise ValueError(f"Transport digest mismatch: {name}")
    if row["encoding"] == "gzip":
        with gzip.open(gathered, "rb") as source, output.open("xb") as target:
            shutil.copyfileobj(source, target)
        gathered.unlink()
    else:
        gathered.rename(output)
    if digest(output) != row["sha256"] or output.stat().st_size != row["size"]:
        raise ValueError(f"Publication digest mismatch: {output.name}")


def extract(archive, folder):
    with zipfile.ZipFile(archive) as z:
        seen = set()
        for item in z.infolist():
            path = PurePosixPath(item.filename)
            if path.is_absolute() or ".." in path.parts or "\\" in item.filename:
                raise ValueError("Unsafe path in archive.")
            if stat.S_ISLNK(item.external_attr >> 16) or path in seen:
                raise ValueError("Duplicate path or symlink in archive.")
            seen.add(path)
        z.extractall(folder)


materialize("viewer", tree / "parallax" / "Parallax.html")
if phase == "complete":
    downloads = dest / "downloads"
    research = downloads / "Sky-research.zip"
    observations = downloads / "Sky-data.zip"
    materialize("research", research)
    materialize("observations", observations)
    v22 = tree / "research-data" / "v22"
    extract(research, v22 / "research")
    extract(observations, v22 / "observation-catalogs")
    db = v22 / "research" / "sky.sqlite"
    assert digest(db) == "8aca01f55ca41b2be39f43626aa17995a30b6de5100541e526c2e6c250409963"
    with sqlite3.connect(db.as_uri() + "?mode=ro", uri=True) as cx:
        assert cx.execute("pragma quick_check").fetchone() == ("ok",)
        assert cx.execute("select count(*) from time_atlas").fetchone()[0] == 10842
    for name in ("README.md", "parallax/README.md", "research-data/README.md", "research-data/v22/README.md"):
        out = tree / name
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(staging / "public-documents" / name, out)
print(f"Verified the {phase} publication payload.")
