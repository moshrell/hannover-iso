#!/bin/bash
# Echtes Licht für Gebäude nacheinander (nie zwei zugleich, Speicher): setsid nohup bash blender/pruef/backen.sh <name> … > /tmp/bake/backen.log 2>&1 &     Ohne Namen: alles aus /tmp/bake/liste (w.sh fertig), wartet auf weitere.
cd "$(dirname "$0")/../.."
eins(){ LSPP=56 python3 blender/koerper.py $1 14 > /tmp/bake/$1.log 2>&1; r=$?; echo "$(date +%T) $1 rc=$r $(grep -h Schnitt /tmp/bake/$1.log) $(grep KÖRPER /tmp/bake/$1.log | cut -c1-110)"; }
if [ $# -gt 0 ]; then for n in "$@"; do eins $n; done; echo ALLES; exit; fi
touch /tmp/bake/fertig; while [ ! -e /tmp/bake/stop ]; do n=$(grep -vxFf /tmp/bake/fertig /tmp/bake/liste | head -1); [ -z "$n" ] && { sleep 5; continue; }; eins $n; echo $n >> /tmp/bake/fertig; done
