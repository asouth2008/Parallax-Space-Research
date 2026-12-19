"""Check identical static viewer and payload data despite runtime gzip variation."""
import base64
import gzip
import hashlib
from pathlib import Path
import re
import sys

payload = re.compile(rb'(<script type="application/octet-stream" id="payload-[^"]+">)(.*?)(</script>)', re.DOTALL)

def digest(path):
    root = Path(path).read_bytes()
    h = hashlib.sha256()
    end = 0
    count = 0
    for m in payload.finditer(root):
        h.update(root[end:m.start(2)])
        v = m.group(2)
        if v.startswith(b"~"):
            v = gzip.decompress(base64.b64decode(v[1:], validate=True))
        h.update(hashlib.sha256(v).digest())
        end = m.end(2)
        count += 1
    h.update(root[end:])
    if count < 80:
        raise ValueError(f"Only {count} embedded payloads found")
    return h.hexdigest(),count

reference, candidate = map(digest, sys.argv[1:])
if reference != candidate:
    raise ValueError(f"Viewer contents differ: {reference} versus {candidate}")
print(f"Viewer static code and all {reference[1]} decoded datasets match ({reference[0]}).")
