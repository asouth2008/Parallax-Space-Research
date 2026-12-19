"""Reassemble the exact v22 Sky-data.zip from the unpacked Roman catalogs."""

from argparse import ArgumentParser
import base64
import hashlib
import json
from pathlib import Path
import tempfile
import zipfile
import zlib

ROOT = Path(__file__).resolve().parents[2] / "research-data" / "v22"
EXPECTED = "0d30d28771bd310da0088288b7a0bdf9febda077286838a1626e55c358c0e4c1"


def rebuild(output):
    if output.exists():
        raise FileExistsError(output)
    rows = json.loads((ROOT / "sky-data-zip-layout.json").read_text())
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        candidate = Path(tmp) / "Sky-data.zip"
        with zipfile.ZipFile(candidate, "w", compression=zipfile.ZIP_DEFLATED) as archive:
            for row in rows:
                source = (ROOT / row["source"]).resolve()
                if not source.is_relative_to(ROOT):
                    raise ValueError(f"Input outside the v22 data directory: {source.name}")
                data = source.read_bytes()
                if zlib.crc32(data) != row["crc32"]:
                    raise ValueError(f"Catalog bytes differ: {source.name}")
                gap = base64.b64decode(row["preceding_legacy_manifest"], validate=True)
                if gap:
                    # The original archive has older, unindexed manifest entries.
                    # The viewer's fixed catalog offsets include their bytes.
                    archive.fp.seek(archive.start_dir)
                    archive.fp.write(gap)
                    archive.start_dir = archive.fp.tell()
                info = zipfile.ZipInfo(row["name"], tuple(row["timestamp"]))
                info.compress_type = zipfile.ZIP_DEFLATED
                archive.writestr(info, data, compresslevel=row["level"])
                if (info.header_offset, info.compress_size) != (row["offset"], row["compressed_size"]):
                    raise ValueError(f"ZIP byte layout differs: {source.name}")
        with candidate.open("rb") as handle:
            actual = hashlib.file_digest(handle, "sha256").hexdigest()
        if actual != EXPECTED:
            raise ValueError(f"Archive hash differs: {actual}")
        candidate.rename(output)
    print(f"{actual}  {output}")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, nargs="?", default=Path("Sky-data.zip"))
    rebuild(parser.parse_args().output)
