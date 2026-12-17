#!/bin/bash
set -e

cd Telegram
# CMake otherwise prefers the incidental Python 3.12 pulled in by CMake's RPM.
# Its pyexpat currently requires symbols absent from Rocky 8's libexpat.
# Use the Python 3.11 toolchain explicitly installed by our Dockerfile.
PYTHON=/usr/bin/python3.11
"$PYTHON" -c 'from xml.etree import ElementTree as E; assert E.fromstring("<release/>").tag == "release"'
./configure.sh -D Python3_EXECUTABLE="$PYTHON" "$@"
# KEEP_GOING=1 lets ninja report every failing translation unit in one
# run instead of stopping at the first; the exit status still fails.
cmake --build ../out --config "${CONFIG:-Release}" ${KEEP_GOING:+-- -k 0}
