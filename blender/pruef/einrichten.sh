#!/bin/bash
# Einmal je Cloud-Sitzung: Pakete, Ordner, Modelle von der Website, zwei Betrachter (8790 = gebacken, 8791 = Schnellform). Erwartet /home/claude/hannover-iso und /home/claude/kravets-site.
cd "$(dirname "$0")/../.."; pip install --break-system-packages -q bpy pyoidn shapely mapbox_earcut embreex scipy matplotlib opencv-python-headless fast-simplification 2>&1 | grep -i error
mkdir -p /tmp/schnell/pakete /tmp/bake /tmp/ag /tmp/f; touch /tmp/bake/liste; python3 blender/pruef/einrichten.py || exit 1
[ -e node_modules ] || sh tools/setup-cloud.sh >/dev/null 2>&1
bash blender/pruef/server.sh; sleep 1; for p in 8790 8791; do curl -s -o /dev/null -w "Betrachter $p: %{http_code}\n" http://127.0.0.1:$p/drei.html; done
