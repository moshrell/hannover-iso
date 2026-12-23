# Auftrag: ein Gebäude der 3D-Karte von Hannover auf Nahansicht bringen

Hintergrund: `blender/modelle/<name>.py` baut je ein echtes Gebäude in Metern (`def bau(B)`, Bausteine in `blender/modell.py`, unbedingt zuerst lesen; Ursprung = Gebäudemitte, x längs, y nach unten wie im Luftbild). Auf der Karte öffnet man das Gebäude als Karte, dreht es mit dem Finger und geht bis auf 2 bis 7 m heran. Stepan (Auftraggeber) schaut am Handy sehr nah hin und hat zuletzt gemeldet: „an manchen Gebäuden sind noch Spalten", Teile, die falsch aussehen oder wie angesetzt wirken, und Dinge, die in Wirklichkeit anders sind.

Ziel: Das Gebäude hält von jeder Seite und aus der Nähe stand und stimmt mit dem echten überein. Konkret:
1. **Keine Spalten.** Man darf nirgends in das Innere, hinter eine Wand, hinter einen Giebel oder durch eine Fuge sehen: nicht an Traufe, Ortgang, Dachkehle, Strebepfeilern, Fialen, Türmchen, Anbauten, Gesimsen, nicht von unten. Körper lieber überlappen lassen und hinten/unten schließen, Teile nicht auf 5 cm genau aneinanderstellen. Strebepfeiler, die sich in einer Ecke gegenseitig im Weg stehen, weglassen oder verschieben. Hinter jedem Giebel ein geschlossener Körper.
2. **Nichts Falsches:** keine Fenster, die halb hinter einem Pfeiler stecken; keine schwebenden Teile; keine flimmernden, auf derselben Ebene liegenden Flächen (mindestens 3 cm Abstand); keine unerklärlichen dunklen Striche oder Keile; Schrift ganz auf ihrem Untergrund.
3. **Wie in echt:** Eingänge (Tiefe der Portale!), Fensterzahl und -formen, Giebel, Turmhelm, Dachformen und Farben mit den Fotos vergleichen und Abweichungen beheben.
4. **Feinere Details, wo man nah hinschaut:** Portale mit gestuften Laibungen, Türen mit Füllungen und Beschlägen, Stufen, Gesimse, Dachrinnen, Kreuzblumen. Mit Maß: Dreieckszahl höchstens etwa um die Hälfte erhöhen (Ratsche: Paket unter 2,5 MB; Rathaus unter 9 MB).

Was schon gut ist, bleibt. Kein Neubau ohne Grund; Lage, Achsen, Höhen (aus Landesdaten) und `BLICK` bleiben, außer sie sind falsch.

## Werkzeug (immer mit `AG=<dein Kürzel>` davor; Bilder liegen dann in /tmp/ag/<Kürzel>/)
- `bash blender/pruef/w.sh form <name>`: Modell bauen (Sekunden, flaches Prüflicht). Danach erst schauen.
- `bash blender/pruef/w.sh luecken <name>` → dz.jpg: die größten Stellen, an denen man ins Innere sieht (rot), vergrößert. `K=16` für mehr. Rot in engen, echten Winkeln (tiefe Nischen, Höfe) ist harmlos; alles andere beheben. Die Zahl „Summe m²" soll deutlich fallen. Das Werkzeug findet nicht alles: selbst nah hinschauen.
- `bash blender/pruef/w.sh punkt <name> "x,y,z,R,az,el" …` → dl.jpg: Blick auf einen Modellpunkt mit Radius R Metern; az 0 = von +x, 90 = von +y, -90 = von -y; el = Höhe in Grad.
- `bash blender/pruef/w.sh schau "n=<name>&yaw=…&pit=.1…1.4&zo=1…6&a=1" …` → dd.jpg: so sieht es der Besucher (yaw rundum 0…6.28, `t=x,y,z` Zielpunkt im Paketsystem). Rundum mindestens 8 Blicke, flach und von oben, und nah an Portal, Turm, Traufe.
- Fotos: `/tmp/f/*.jpg` (Kürzel = erste drei Buchstaben, z. B. chr_1.jpg), weitere über Wikimedia Commons holen (`python3 /tmp/f/wf.py "<Suchwort>" <kürzel> 5 0 "<filter>"`, oder WebSearch/WebFetch/curl auf commons.wikimedia.org). Fotos sind nur Vorlage, sie kommen nicht ins Repo. Höhen und Grundrisse: `/tmp/geo` nur falls nötig.
- `bash blender/pruef/w.sh fertig <name>`: Gebäude fertig, kommt in die Warteschlange fürs echte Licht. Erst aufrufen, wenn du es wirklich für fertig hältst, und danach nicht mehr ändern. Unveränderte Gebäude nicht melden.

## Regeln
- Nur die Dateien deiner Gebäude in `blender/modelle/` ändern. `modell.py`, `koerper.py`, `bau.py`, Seite und andere Gebäude nicht anfassen; brauchst du einen Helfer, schreib ihn in deine eigene Datei. Fehler in gemeinsamen Dateien am Ende melden.
- Kein git, kein Veröffentlichen, kein `koerper.py` mit Licht, keine Kartenrechnung: das macht der Koordinator. Rechner hat 2 Kerne und 8 GB für alle: keine eigenen Blender-Läufe außer w.sh, keine Schleifen im Hintergrund.
- Bilder wirklich ansehen (Read) und kritisch sein: der Auftraggeber sieht jeden Spalt.
- Schlussbericht kurz: pro Gebäude, was falsch war und geändert ist, was bewusst bleibt, Lückensumme vorher → nachher. Nur behaupten, was du geprüft hast.

## Sparsam arbeiten
Das Nutzungskontingent ist knapp (eine Runde ist schon daran abgebrochen). Pro Gebäude etwa: Fotos einmal zusammen ansehen, Datei in einem Zug überarbeiten, 3 bis 5 Prüfbilder (Montagen), nachbessern, melden. Keine zweite Runde für Kleinigkeiten, die nur aus 2 m Abstand auffallen. Jedes Gebäude sofort nach Abschluss mit `fertig` melden, dann das nächste. Bilder in Montagen bis etwa 1600 px Breite.
