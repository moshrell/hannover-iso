#!/bin/bash
# Werkzeug für die Arbeit an einem Gebäude: AG=<Kürzel> bash blender/pruef/w.sh form|schau|licht|punkt|luecken|fertig …   (Bilder nach /tmp/ag/$AG/)
export AUS=/tmp/ag/${AG:?AG fehlt}; mkdir -p $AUS; cd /home/claude/hannover-iso; was=$1; shift
slot(){ while :; do for i in 1 2; do exec 9>/tmp/bake/slot$i; flock -n 9 && return; done; sleep .5; done; }
case $was in
 form) export WEB_AUS=/tmp/schnell; slot; python3 blender/koerper.py $1 0 2>&1 | grep "KÖRPER\|!!\|Error\|line" | cut -c1-200;;
 schau) export PORT=8791; [ "$ECHT" ] && PORT=8790; slot; rm -f $AUS/d?.png; node blender/pruef/d.mjs ${W:-900} ${H:-700} "$@"; montage $AUS/d?.png -tile ${T:-2}x -geometry +3+3 $AUS/dd.jpg; echo $AUS/dd.jpg;;
 licht) slot; n=$1; shift; rm -f $AUS/ls_*.png; python3 blender/pruef/lichtschau.py $n "$1" $AUS/ls.png ${SPP:-16} ${W:-800} 2>&1 | grep -iE '!!|error|line' | cut -c1-200; montage $AUS/ls_*.png -tile ${T:-2}x -geometry +3+3 $AUS/ls.jpg; echo $AUS/ls.jpg;;
 punkt) export WEB_AUS=/tmp/schnell; slot; python3 blender/pruef/dl.py "$@"; echo $AUS/dl.jpg;;
 luecken) export WEB_AUS=/tmp/schnell; slot; python3 blender/pruef/dz.py -n ${K:-12} $1; echo $AUS/dz.jpg;;
 fertig) echo $1 >> /tmp/bake/liste;;
esac
