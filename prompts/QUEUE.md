# Очередь зданий

Таблицу читает `tools/queue.py`. Статус здесь ставит сборщик (главный чат), агенты его не правят:
- `ready` — материал есть, можно брать;
- `wartet` — ждёт материал от Степана;
- `fertig` — сделано и влито в `main`;
- `manuell` — Степан уже ведёт это здание вручную в своём чате (ветки ещё может не быть), `claim` его не берёт.

«Занято» определяется не этой таблицей, а наличием ветки `lm/<id>` в репозитории: её создаёт команда `python3 tools/queue.py claim` (создание ветки атомарно, два агента не возьмут одно здание). Порядок строк = приоритет. Строки `p_<id>` — доработка уже готового здания (`prompts/POLISH.md`), `p_licht` — общий свет и плавность карточек; здание `<id>` в `ref/` и `landmarks/` — то же, что в строке выше.

| id | статус | что это |
|---|---|---|
| nordlb | fertig | NORD/LB (стеклянная башня и квартал), v1 в mitte2.js |
| marktkirche | fertig | Marktkirche, v1 в altstadt.js |
| altesRathaus | fertig | Altes Rathaus, v1 в altstadt.js |
| leineschloss | fertig | Leineschloss / Landtag (файл Степана назывался votum) |
| heinzvonheidenarena | fertig | стадион Hannover 96 (бывш. HDI-Arena) |
| aegidienkirche | fertig | Aegidienkirche (руина-мемориал), v1 в mitte.js |
| neustaedter | fertig | Neustädter Hof- und Stadtkirche, v1 в mitte2.js |
| gartenkirche | fertig | Gartenkirche St. Marien, новое |
| vwtower | fertig | VW-Tower (старая радиобашня), новое |
| heizkraftwerklinden | fertig | Heizkraftwerk Linden, новое |
| telemax | fertig | Telemax (282 м, вне зоны плиток), новое |
| landesmuseum | fertig | Landesmuseum, v2 → доработка по кадрам |
| welfenschloss | fertig | Welfenschloss, v2 → доработка по кадрам |
| wangenheim | fertig | Wangenheimpalais, v1 в mitte2.js |
| beginenturm | fertig | Beginenturm, малая точка, v1 в mitte2.js |
| georgenpalais | fertig | Georgenpalais (Wilhelm-Busch-Museum), новое |
| anzeiger | fertig | Anzeiger-Hochhaus (Höger 1928, клинкер, зелёный купол), v1 в mitte2.js |
| ihmezentrum | fertig | Ihme-Zentrum (бруталистский комплекс, Linden), новое, большое |
| hcc | fertig | HCC / Stadthalle с Kuppelsaal, новое, вне зоны плиток |
| markuskirche | fertig | Markuskirche (Hannover-List), новое |
| p_licht | fertig | Свет и плавность анимации в карточках (studio.js/studio.css), без перерисовки зданий |
| p_aegidienkirche | fertig | Доработка: Aegidienkirche |
| p_altesRathaus | fertig | Доработка: Altes Rathaus |
| p_marktkirche | fertig | Доработка: Marktkirche |
| p_leineschloss | fertig | Доработка: Leineschloss / Landtag |
| p_heinzvonheidenarena | fertig | Доработка: Heinz von Heiden Arena |
| p_neustaedter | fertig | Доработка: Neustädter Hof- und Stadtkirche |
| p_gartenkirche | fertig | Доработка: Gartenkirche St. Marien |
| p_vwtower | fertig | Доработка: VW-Tower |
| p_heizkraftwerklinden | fertig | Доработка: Heizkraftwerk Linden |
| p_telemax | fertig | Доработка: Telemax |
| p_landesmuseum | fertig | Доработка: Landesmuseum |
| p_welfenschloss | fertig | Доработка: Welfenschloss (Universität) |
| p_wangenheim | fertig | Доработка: Wangenheimpalais |
| p_beginenturm | fertig | Доработка: Beginenturm |
| p_georgenpalais | fertig | Доработка: Georgenpalais |
| p_anzeiger | fertig | Доработка: Anzeiger-Hochhaus |
| p_ihmezentrum | fertig | Доработка: Ihme-Zentrum |
| p_hcc | fertig | Доработка: HCC / Stadthalle |
| p_markuskirche | fertig | Доработка: Markuskirche |
| p_nordlb | fertig | Доработка: NORD/LB |
| p_neuesRathaus | fertig | Доработка: Neues Rathaus |
| p_opernhaus | fertig | Доработка: Opernhaus |
| p_hauptbahnhof | fertig | Доработка: Hauptbahnhof |
| p_kreuzkirche | fertig | Доработка: Kreuzkirche |
| p_waterloo | fertig | Доработка: Waterloosäule |
| p_kroepcke | fertig | Доработка: Kröpcke-Uhr |
| p_christuskirche | fertig | Доработка: Christuskirche |
| p_clemens | wartet | Доработка: Basilika St. Clemens |
