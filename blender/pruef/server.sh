#!/bin/bash
# Betrachter (neu) starten, nach jeder Pause der Sitzung nötig
R="$(cd "$(dirname "$0")/../.." && pwd)"
curl -s -o /dev/null http://127.0.0.1:8790/ || (cd $R/blender/web && setsid nohup python3 -m http.server 8790 --bind 127.0.0.1 >/dev/null 2>&1 &)
curl -s -o /dev/null http://127.0.0.1:8791/ || (cd /tmp/schnell && setsid nohup python3 -m http.server 8791 --bind 127.0.0.1 >/dev/null 2>&1 &)
