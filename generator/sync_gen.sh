#!/bin/bash
# rebuild, copy site into deploy clone (keeps .git), include generator sources
set -e
cd /workspace/domsbarbershop-v2-gen
python3 build.py
D=/workspace/domsbarbershop-v2-deploy
find $D -mindepth 1 -maxdepth 1 ! -name .git ! -name generator -exec rm -rf {} +
cp -a /workspace/domsbarbershop-v2-site/. $D/
rm -f $D/generator/b[1-4].py; rm -rf $D/generator/src
cp -a *.py *.sh CONCEPT.md src $D/generator/
