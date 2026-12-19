"""Rebuild the v22 HTML using source here and assets from a verified local copy."""

from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path, PurePosixPath
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ARCHIVE_SHA256 = "6ed7c5817ed911aae00f7a10b8cfc9400c1159802be7b584bc4a97254a4dbd18"
VIEWER_SHA256 = "a81346ff591fa7b00b80906dc77846deebe1a5a449c172dc1e1476726dc48fc7"
SOURCE = Path(__file__).resolve().parent.parent / "cosmos"


def digest(path):
    with path.open("rb") as handle:
        return sha256_file(handle)


def sha256_file(handle):
    result = sha256()
    for chunk in iter(lambda: handle.read(1024 * 1024), b""):
        result.update(chunk)
    return result.hexdigest()


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, nargs="?", help="Local v22 Sky-research.zip")
    parser.add_argument("--unpacked", type=Path, help="Root of the unpacked v22 research archive")
    parser.add_argument("-o", "--output", type=Path, default=Path("dist/Parallax.html"))
    args = parser.parse_args()
    if (args.archive is None) == (args.unpacked is None):
        parser.error("choose exactly one of a local archive or --unpacked")
    if args.output.exists():
        parser.error(f"refusing to overwrite {args.output}")
    with TemporaryDirectory(prefix="parallax-build-") as temp:
        root = Path(temp)
        cosmos = root / "cosmos"
        shutil.copytree(SOURCE, cosmos)
        if args.unpacked:
            assets = args.unpacked / "cosmos" / "assets"
            if not assets.is_dir():
                parser.error("the input must contain cosmos/assets")
            if any(path.is_symlink() for path in assets.rglob("*")):
                parser.error("viewer assets must not contain symbolic links")
            shutil.copytree(assets, cosmos / "assets")
        else:
            with args.archive.open("rb") as handle:
                if sha256_file(handle) != ARCHIVE_SHA256:
                    parser.error("archive does not match the pinned v22 snapshot")
                handle.seek(0)
                with ZipFile(handle) as archive:
                    for entry in archive.infolist():
                        name = PurePosixPath(entry.filename)
                        if name.parts[:2] != ("cosmos", "assets") or entry.is_dir():
                            continue
                        if ".." in name.parts or "\\" in entry.filename:
                            raise ValueError(f"invalid asset path: {entry.filename}")
                        archive.extract(entry, root)
        subprocess.run([sys.executable, "make.py"], cwd=cosmos, check=True)
        viewer = root / "Parallax.html"
        actual = digest(viewer)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("xb") as output, viewer.open("rb") as built:
            shutil.copyfileobj(built, output)
        print(f"{actual}  {args.output}")
        if actual == VIEWER_SHA256:
            print("Matches the archived v22 viewer byte for byte.")
        else:
            print("Differs from the archived v22 viewer. Source edits or runtime differences can change the hash.")


if __name__ == "__main__":
    main()
