#!/bin/sh
# Run inside an extracted working copy of cosmos. Online mode needs space for the large archive products.
set -eu
if [ "${1:-}" = "--online" ]; then
 python scan17.py bar
 python wfi17.py
 python sample17.py
 python extract17.py
 python hosts17.py
 python phot17.py
 python getplanet17.py
 python -c 'from getplanet17 import *;sources13.fetch({k:base+k for k in more()})'
 python neighbors17.py
 python zoom17.py
 python stamps17.py
 python fold17.py
 python history17.py
fi
python gravity17.py
python gas17.py
python bridge17.py
python database.py
python verify17.py
python make.py
