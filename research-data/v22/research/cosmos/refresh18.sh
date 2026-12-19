#!/bin/sh
# Run from an extracted copy of cosmos with the existing dependencies installed.
set -eu
python depth18.py
python history18.py
python ring18.py
python poster18.py
python database.py
python verify18.py
python make.py
