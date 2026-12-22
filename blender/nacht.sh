#!/bin/sh
# Alles rendern, fortsetzbar: sh blender/nacht.sh   (je Prozess wenige Stücke, damit der Speicher frei bleibt)
cd "$(dirname "$0")/.."
[ -f blender/out/neuesRathaus.json ] || node blender/export.mjs
for w in "${@:-kern nah karten stadt}"; do for k in $w; do
  i=0; while [ $i -lt 400 ]; do python3 blender/karte.py $k 4 2>&1 | grep -E "Stufe|fertig|!!|Error|fehlt|line" ; r=$?; i=$((i+1)); python3 -c "
import sys; sys.path.insert(0,'blender')
" ; [ "$(python3 blender/offen.py $k)" = "0" ] && break; done; done; done
echo FERTIG
