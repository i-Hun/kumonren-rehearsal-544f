#!/bin/sh
# Builds report.pyz with the pinned dependencies inside.
set -eu
rm -rf build report.pyz
mkdir build
pip install --quiet --target build -r requirements.txt
cp -r app build/app
python -m zipapp build --main app.entry:main --output report.pyz
