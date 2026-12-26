# Blender-версия карты Ганновера

Те же здания и та же проекция, что у карты на сайте, но настоящая 3D-сцена и рендер Cycles. На живой сайт не выложено, только артефакт для просмотра: https://claude.ai/artifact/Eq89cRDPKQbdvkdFSTWdx2

## Как устроено
1. `export.mjs`: запускает модули из `landmarks/all.js` с «записывающим» ядром и сохраняет каждое здание как 3D-поверхности (`out/<имя>.json`). Рисовать здание второй раз не нужно: поправил модуль, перезапустил экспорт. Модули, где круглые тела рисуются силуэтом (VW-Tower, Heizkraftwerk, самолёты), подменяются в начале файла на тела вращения; если код модуля изменился, экспорт остановится с сообщением.
2. `bau.py`: сцена. Окна вырезаны в стенах и утоплены, карнизы и лизены из линий чертежа, материалы по классам CSS (`st`, `bk`, `cu`…), дома, дороги, вода, деревья, фонари, машины из `data/mitte.js`, подсветка зданий, камера = проекция карты. Всё случайное привязано к номеру объекта, поэтому соседние куски стыкуются без швов.
3. `karte.py`: рендер кусками, готовое пропускает (`roh/<уровень>/x_y.webp`). `nacht.sh kern karten stadt nah` считает всё подряд, `offen.py` показывает, сколько осталось. Два процесса сразу не запускать: не хватает памяти (пик ≈ 4,4 ГБ).
4. `pyramide.py`: уровни масштаба, карточки, пакеты для артефакта (`web/`). Страница: `seite.html` → `web/index.html`, `app.js`.

## Карточка = здание в 3D
- `modelle/<имя>.py`: своя модель каждого из 36 зданий, `def bau(B)`. Настоящие метры, начало координат в центре здания, x вдоль оси, y как на аэрофото (вниз). Набор деталей в `modell.py` (стены с окнами, фронтоны, контрфорсы, балюстрады, часы, шрифт, `loch()` для стен с настоящими проёмами). `BLICK` = с какой стороны карточка открывается, `KIRCHE` = 1 витражи, 2 прозрачные церковные окна.
- Размеры сняты с открытых данных земли (LGLN: аэрофото 10 см, карта высот 1 м), детали фасадов по фото с Wikimedia Commons. Фото только как образец, в файлы они не попадают. Подпись LGLN (CC BY 4.0) на странице обязательна.
- `koerper.py <имя|alle> [лучи]`: считает свет в Cycles и пишет `web/pakete/k_<имя>.json`. 24 луча для готового, 0 для быстрой проверки формы (секунды, без света). Проверка в браузере (страница `drei.html`, скопировать в `web/`): `web/drei.html?n=<имя>&yaw=…&pit=…&zo=…&a=1|0`.
- `flicken.py <имя|alle>`: убирает чёрные пятна в готовом пакете без пересчёта (в `koerper.py` вызывается сам).
- `dicht.py <имя|alle>`: ищет щели лучами со всех сторон, показывает, где видно внутренность здания. Запускать после каждой новой формы. Мелкие остатки в узких углах и дворах ложные.
- `reiter.py`, `plastik.py`, `mosaik.py`: скульптуры (король на коне, статуя, лев) и мозаика Markuskirche, результат в `modelle/*.npz`. Мозаика сделана по фото Misburg3014 (Wikimedia Commons, CC BY-SA 3.0), подпись стоит в тексте карточки (`ru.json`), не убирать.
- Новое здание без рисованного модуля (так сделаны `herrenhausen`, `gehry`, `kuenstlerhaus`, `boerse`, `bethlehemkirche`): `python3 tools/lm-neu.py имя=w<OSM>` (место и оси в `data/mitte.js`, заготовка `out/`; после `prep.py` повторить), `landmarks/meta/<имя>.json` + `tools/build-landmarks.py`, текст в `ru.json`, модель, `koerper.py`, `box.py`, куски карты, картинка в `bilder/`, `pyramide.py` (подпись на карту ставит сам), `tools/site.py`.
- `RAHMEN = (x, y, z, радиус)` в модели: карточка сначала показывает только этот круг (дворец без всего сада).
- `SATT` в модели усиливает цвет вечернего света (электростанция: красный и фиолетовый).
- `pruef/`: набор для работы над одним зданием (`w.sh form|schau|punkt|luecken|fertig`), задание для агентов в `pruef/AUFTRAG.md`. Одно здание, один агент; `modell.py` агенты не трогают.
- `sperre.py` (вызывается из `koerper.py`): сетка мест, куда камере нельзя, лежит в пакете (`kopf.sperre`). Проёмы меньше трёх ячеек считаются закрытыми, поэтому внутрь не залететь.
- Совпадающие плоскости не мигают: `dreid.js` даёт материалам твёрдый порядок (`rang`). Разница плоскостей меньше 1 см всё равно лишняя, лучше не делать.
- Свет в `koerper.py`: наружная сторона грани определяется по синеве неба; если угол грани спрятан в соседнем камне, меряется ближе к середине. Без этого бывают чёрные грани.
- Известные мелочи `modell.py`: `leiste()` снизу и сзади открыта, `gaube(spitz=False)` открыта сбоку, `wand()` с неверным направлением ставит окна наружу.
- `modelle/neuesRathaus.npz` делает `modelle/neuesRathaus_plastik.py` (нужны `fast-simplification`, `scikit-image`). Без фото-подтверждения: северная сторона Christuskirche, западный портал Aegidienkirche, дверь колонны Ватерлоо.
- `dreid.js`: просмотр без библиотек (WebGL2): вращение, приближение, вечер/ночь, часы по времени посетителя. Нет WebGL2: показывается картинка из `bilder/`.
- `box.py` после правки моделей: рамки зданий, стрелки часов на карте и дома OSM, которые надо убрать под моделью (`box.json`).
- `tex.py`: фактуры камня, кирпича, дерева (`medieval_wood`) и литого металла (`rust_coarse_01`) из `tex/` (Poly Haven, CC0). Какой материал какую берёт: `SCHICHT` в `koerper.py`; материал без записи там выглядит гладкой заливкой. `tools/stoffe.py` ставит дерево и металл в уже готовые пакеты без запекания. `ru.json`: русские тексты карточек.

## Здания «как на фото» (24.12.2026)
Готовы шесть: `neuesRathaus`, `marktkirche`, `opernhaus`, `altesRathaus`, `herrenhausen`, `hauptbahnhof`. На сайте с 25.12.2026, и в карточках, и на карте. Ещё восемь сделаны 26.12.2026 (модель по фото и свет): `kreuzkirche`, `aegidienkirche`, `anzeiger`, `landesmuseum`, `leineschloss`, `wangenheim`, `clemens`, `neustaedter`. Партия 3 (26.12.2026): `boerse`, `kuenstlerhaus`, `gehry`, `nordlb`. Остальные здания идут прежним путём, `dreid.js` для них ничего не меняет (`kopf.lk` нет): и порядок граней у них старый, с новым у церкви в Гердене вылезала полоса на крыше.
- **Новое здание на этот уровень**: файл `lichtplan/<имя>.py` (`plan(c, d)` и `AN`, `FARBE`, `EXP`, `KARTE`, `KONF`); остальное включается само. Задание для чата целиком: `prompts/FOTO.md`; свет и инструменты: `pruef/AUFTRAG.md`, вторая часть.
- **Мигание вблизи** меряет `pruef/paar.mjs` (пары кадров со сдвигом камеры 0,1–0,3 мм, ракурсы из `pruef/blicke.py`), двойные плоскости до запекания показывает `pruef/doppelt.py`.
- **Свет** (`licht.py`): свой план на здание. Опера и вокзал по ночным фото Commons, ратуша тоже; Marktkirche, Старая ратуша и дворец сверены 26.12.2026 с вечерними снимками из фотобанков и hannover.de. Лицензия для сверки не важна: снимки только смотрим, в репозиторий и на сайт они не попадают. Башня Marktkirche светится сверху, портал изнутри золотой; ратуша янтарная, крыши тёмные; у дворца золотые лестница, каскад и фонтан. `AN` = доля тёмных окон, `FARBE` и `EXP` = цвет материалов и яркость только в просмотре.
- **Без окружения** (решение Степана 25.12.2026): у пяти зданий только сухая площадь, уходящая в темноту, и дальние огни улиц (`stadtbild.py`); дома, деревья, столбы и пути убраны, отражения нет. Пруд и парк остались только у новой ратуши (`umwelt.py`).
- **Мигание**: плоскости, лежащие почти вплотную, спорили за место. Порядок материалов задаёт `rang` в `dreid.js` (тёмный проём под стеклом), при одном материале выигрывает более светлая. Проверка `node blender/pruef/blinken.mjs <порт> <имя>`: выше 30 из 255 искать причину; 10–20 это мелкие детали размером с точку.
- **Световая карта** (`lichtkarte.py`): свет больших плоскостей картинкой 20 см на точку, шум убирает `pyoidn`. Наружную сторону решают 24 точки при одном прямом небе; под горизонтом небо чёрное, иначе оно светит в пустой дом. Высота картинки должна быть не больше 4096, иначе не откроется на телефоне.
- **`erloeserkirche`** (26.12.2026, Allerweg): сразу по этому способу. План OSM, крыши из лазерного скана DOM1, высоты сняты с фото: положение камеры решено по плану и фокусному расстоянию, ошибка 1–8 точек. Ночного фото не нашлось вообще, свет правдоподобный. Не видно ни на одном фото: южная стена хора и восточная стена за ризницей; дверь южного крыльца и рельеф в тимпане упрощены. Ограда и фонтан не поставлены (карточки без окружения).
- **Новое здание, порядок**: `out/<имя>.json` (cx, cy, phi), модуль, `licht.lichter` + `stadtbild.KONF`, `landmarks/meta/<имя>.json` и та же запись в `landmarks/meta.js`, `route.json`, `lm` в `data/mitte.js`, `ru.json`; запечь; `python3 blender/box.py <имя>` (дополняет, чужие пакеты не нужны); плитки 4 и 5; `pyramide.py`; `bilder`; `tools/einsetzen.py … modelle` и `… kacheln`; `tools/teilen.py`.
- **Мигание** (26.12.2026): поверхности в одной плоскости вырезает `schnitt.py` (сам вызывается из `koerper.py`, только для зданий с планом света). В модели: части не вровень внахлёст, `pfad` и `trichter` с одинаковым `k`, ядро на 5+ см внутри стен. Стены в одной плоскости, смотрящие наружу в разные стороны, разделяет `lichtkarte.teile`. После запекания обязательно `node blender/pruef/vergleich.mjs <порт старых> <порт новых> <картинка> <имена>`: показывает потемневшие или пропавшие стены. У остальных зданий (без плана света) перекрытия остались.
- **Проверка**: `pruef/lichtschau.py` (свет в Cycles за минуту), `pruef/fotoschau.py` (ратуша с точки фотографа), `drei.html?n=…&a=1`.
- **Запекание**: `LSPP=56 python3 blender/koerper.py <имя> 14`, 10–20 минут без видеокарты, пакет 3–8 МБ (ратуша 15). Второе параллельно не помещается в память.
- Бронзовые двери Marktkirche: рельефы Герхарда Маркса (1959) защищены, поэтому узор свой.
- **На карте** те же лампы и окна (`karte.py`), сила `licht.KARTE`: карта экспонирована ярче просмотра. Поставить одно здание, не трогая остальное и Герден: пакет в `web/pakete`, картинки `bilder/`, `python3 tools/einsetzen.py <папка karte-3d> modelle <имя>`; плитки пересчитать, `pyramide.py`, потом то же с `kacheln`.
- **Только часть карты**: `NAMEN=a,b python3 blender/teilkarte.py rendern 5`, `rendern 4`, затем `bauen <папка karte-3d>`; `roh/` может быть пустой.
- **Без подтверждения по фото** у восьми новых: ночной свет Kreuzkirche, Landesmuseum, Wangenheim, Neustädter Kirche (ночных снимков не нашлось); у Aegidienkirche западный портал и высота восточных фронтонов (по фото, не по карте высот); у Clemens северная сторона и место двух боковых дверей; у Leineschloss дворовые фасады; у Anzeiger нижние два ряда окон сзади. Рельефы Landesmuseum: группа фигур своего рисунка, не копия.
- **Партия 3, без подтверждения по фото**: Börse: южная и задняя стороны, крыша, свет боковых сторон (есть вечерний снимок портала, ночного снимка всего дома нет); Künstlerhaus: боковые и дворовые фасады, крыши; Gehry-Tower: дворовая сторона и задний фасад синей пристройки; NORD/LB: форма стеклянных складок в холле и низ башни во дворе, вечерний свет двора и стеклянной короны.
- **Gehry-Tower**: основание стоит по линии двух улиц, поворот около 22° набирается по высоте. Прежнее основание было снято с контура OSM, где смешаны низ и верх. Глухая стена к соседу с одним рядом окон, ночью синяя (фото).
- **NORD/LB**: точки башни посчитаны по пяти кадрам Google Earth (`ref/nordlb/foto` 07, 08, 10, 13, 15), камеры вписаны по известным углам, разброс 1–2 м. Направления в `ref/nordlb/INDEX.md` завышены примерно на 15°. Стойки фасада в материале `tm`, стена за стеклом `dark`: иначе световая карта выше 4096. Надписи NORD/LB сняты: на просмотренных фото их нет.
- **Известное, общее (`dreid.js`, не правлено)**: в режиме поздней ночи каменная кладка `kst` (цоколь Künstlerhaus) светлее, чем должна: рельеф кладки получает верхний свет. У NORD/LB один ракурс из 40 (камера вплотную к крыше, башня вдали) рябит: сдвиг по глубине между материалами растёт с расстоянием.
- **Künstlerhaus**: львы и музы свои (`modelle/kuenstlerhaus_plastik.py` → `kuenstlerhaus.npz`). Люстра над улицей (Stephan Huber) не поставлена, есть только её свет.
- Проверка основания по фото: известные углы дома, неизвестная камера, `scipy.optimize.least_squares`; неверное основание даёт ошибку в разы больше.
- Известное: у ратуши деревья летние; медные крыши на карте бирюзовее, чем в карточке; ролик карты на странице работ снят со старым светом.

## Нужно
`pip install bpy pyoidn shapely mapbox_earcut opencv-python-headless` (bpy под свою версию Python), `CHROME=…` для экспорта. Без видеокарты: кусок 2048×2048 ≈ 3 мин на 2 ядрах, вся карта ≈ 7 ч; на видеокарте Степана было бы минуты.

## Известное
- Уровень «весь город» (`stadt`) считается в лёгком режиме `KLEIN` (без машин, мачт, рельсов, надстроек): полный не влезает в память. Внутри центра поверх него кладётся уменьшенный подробный рендер.
- Яркость для телефона, тёплые огни издалека и мягкий край города делает `pyramide.py` (`ton`, `saum`), рендер для этого пересчитывать не нужно.
- Две земляные поверхности на одной высоте дают сплошной чёрный: у каждой в `bau.py` своя высота (`hoehe`).
- Папки `out/`, `roh/`, `roh_alt/`, `web/` в git не лежат (пересчитываются).
- Стрелки часов на рендере не нарисованы: их рисует страница по времени посетителя (`uhren` из `box.json`; для прежней карты `clocks` из `tiles/meta.json`).
- Аэропорт и ратуша при расчёте света занимают до 5,4 ГБ: рядом ничего не запускать.
- Мелкие детали крыш дальних домов условные (в OSM их нет).

## Сайт
`tools/site.py` собирает `public/vorschau/karte-3d` в kravets-site: `t/` плитки, `m/*.bin` модели (4 байта длины, JSON, gzip), `g/` картинки, `daten.js`, `lm.json`. Код страницы: `site/karte3d.{js,css}` (логика та же, что в `app.js`; правки просмотра делать в обоих), разметка в kravets-site `src/components/HannoverKarte.astro`. `pruef/wand.mjs <порт> <имена>` проверяет, что камера не проходит сквозь стены. Порядок зданий: `landmarks/route.json`; только порядок или код страницы обновить без пересборки плиток: `python3 tools/route.py`. У каждого здания свой адрес `/hannover-karte/<slug>/` (адреса в `landmarks/slugs.json`, выданные не менять: ими уже поделились); картинки для превью ссылок `python3 tools/teilen.py` → `public/works/karte/`, запускать после изменения плиток или нового здания (`site.py` делает сам).

## Gehrden
- Fünf Gebäude: `gmargarethen`, `gbonifatius`, `gburgbergturm`, `grathaus`, `gmuehle`. Kein Ratskeller (Entscheidung Stepan). Auf der Karte schaltet „Hannover | Gehrden“ um (`ORT` in `site/karte3d.js`).
- Daten: `data/gehrden.json` (Häuser, Straßen, Höhe der Wahrzeichen) und `data/gehrden.npz` (Gelände des Gehrdener Bergs, 18.900 Bäume), beide aus `tools/gehrden-daten.py` (OSM über BBBike, Höhen LGLN DGM1/DOM1). `bau.mitte()` hängt sie hinten an, `data/mitte.js` bleibt unverändert: Hausnummern steuern den Zufall, sonst passen neue Kacheln nicht zu den fertigen.
- Gelände: `bau.gelaende(x, y)` ist außerhalb von Gehrden 0. Boden und Straßen folgen ihm, Häuser stehen waagerecht am Hang, Wahrzeichen und ihre Strahler werden um `bau.hoch(name)` gehoben. `freie_sicht` nimmt Bäume weg, die im Bild vor einem Wahrzeichen stehen.
- Hausdächer in Gehrden kommen aus dem Laserscan, kleine Bauten unter Bäumen werden nach Grundfläche begrenzt (`kappen`).
- Nur Gehrden neu rechnen (Hannover bleibt unberührt, etwa 45 Minuten ohne Grafikkarte): `python3 blender/einsatz.py offen`, `… rendern 4|1|5 3` bis nichts offen ist, dann in kravets-site den Stand von `public/vorschau/karte-3d` VOR Gehrden herstellen und `… bauen ../kravets-site/public/vorschau/karte-3d`. Standbilder vorher mit `bilder.mjs`.
- Lage der Modelle: `tools/gehrden.py` (OSM-API) → `out/`. Fehlen `out/` und `web/pakete` der übrigen Gebäude, lassen sie sich aus `m/*.bin` der Website und `lm` in `data/mitte.js` zurückholen; `box.py` braucht alle.
- Gehrden liegt 8 bis 9 km vom Kartenursprung: Musterkoordinaten geneigter Flächen werden in `koerper.py` deshalb auf die Gebäudemitte bezogen (float16).
- `gmargarethen`: Fenster der Nord- und Ostseite und der Sakristei ohne Foto-Beleg.
- `grathaus`: Westseite ohne Foto; Nordseite im Zustand vor dem Anbau (Baustelle Sommer 2026), nach Fertigstellung nachziehen. Baujahr und Architekt nicht belegt, deshalb nicht in den Texten.
- `gbonifatius`: Westseite und Flachbau ohne Foto. `gburgbergturm`: Brüstung 22,1 m über der Tür (DOM1), Schuppen in Wirklichkeit grün, auf Wunsch von Stepan neutral; Rückseite des Schuppens und Innenmauern der Ruine vereinfacht. `gmuehle`: Fensterverteilung nur auf der Türseite belegt.
- Keine Fallrohre und freien Stangen: Stepan stören Teile, die in der Luft enden.
- Im Betrachter entscheidet der Materialrang (`rang` in `dreid.js`), was bei wenigen cm Abstand vorn liegt. Putzwände brauchen ein Material mit Rang 1 (`pl…`), sonst verschwinden aufgesetzte Rahmen; dafür gibt es `plo` (ockergelb).
