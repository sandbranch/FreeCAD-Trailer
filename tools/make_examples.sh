#!/bin/sh
# Build the example teardrops and tiny houses in FreeCAD (under xvfb),
# render them, and write the examples page:
# tests/out/examples/site/index.html. TRAILER_SHOT=2800x1800 sets the
# image size (default 1400x900).
set -u
cd "$(dirname "$0")/.."
mkdir -p tests/out/examples
CAP="systemd-run --user --scope -q -p MemoryMax=2G -p MemorySwapMax=0"
for script in examples_gui.py house_examples_gui.py; do
    env -u WAYLAND_DISPLAY -u DISPLAY timeout 900 $CAP xvfb-run -a -s "-screen 0 1920x1200x24" \
        flatpak run --socket=x11 --nosocket=wayland --env=QT_QPA_PLATFORM=xcb \
        --env=FREECAD_USER_HOME="$PWD/tests/out/fchome" --env=TRAILER_SHOT="${TRAILER_SHOT:-1400x900}" --env=LIBGL_ALWAYS_SOFTWARE=1 org.freecad.FreeCAD tools/$script \
        >/dev/null 2>&1
done
cat tests/out/examples/log.txt tests/out/examples/houses_log.txt
grep -q EXAMPLES_OK tests/out/examples/log.txt || exit 1
grep -q HOUSES_OK tests/out/examples/houses_log.txt || exit 1
python3 tools/examples_page.py
