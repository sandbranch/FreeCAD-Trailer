#!/bin/sh
# Run the FreeCAD-side tests against the Flatpak FreeCAD, one at a time,
# each capped at 2 GB of memory. Results land in tests/out/.
set -u
cd "$(dirname "$0")/.."
mkdir -p tests/out
CAP="systemd-run --user --scope -q -p MemoryMax=2G -p MemorySwapMax=0"
FC="flatpak run --env=FREECAD_USER_HOME=$PWD/tests/out/fchome --command=FreeCADCmd org.freecad.FreeCAD"
status=0

timeout 900 $CAP $FC tests/fc_headless_test.py >/dev/null 2>&1
cat tests/out/fc_headless_test.txt
grep -q TRAILER_HEADLESS_OK tests/out/fc_headless_test.txt || status=1
[ "${1:-}" = "--smoke" ] && exit $status

# The GUI test needs a real X server (Qt offscreen has no OpenGL in the
# Flatpak): xvfb, never the desktop. FreeCAD gets its own home in tests/out.
env -u WAYLAND_DISPLAY -u DISPLAY timeout 600 $CAP xvfb-run -a -s "-screen 0 1920x1200x24" \
    flatpak run --socket=x11 --nosocket=wayland --env=QT_QPA_PLATFORM=xcb \
    --env=FREECAD_USER_HOME="$PWD/tests/out/fchome" org.freecad.FreeCAD tests/fc_gui_screenshot.py \
    >/dev/null 2>&1
cat tests/out/fc_gui_screenshot.txt
grep -q TRAILER_GUI_OK tests/out/fc_gui_screenshot.txt || status=1
exit $status
