# Zahl der noch fehlenden Bilder einer Aufgabe
import sys, os, karte as k
w = sys.argv[1]
print(sum(not os.path.exists(f'{k.ROH}/karten/{x}-nacht.webp') for x in k.LB) if w == 'karten' else sum(not os.path.exists(f'{k.ROH}/{l}/{x}_{y}.webp') for l in [{'kern': 4, 'nah': 5, 'stadt': 1}[w]] for x, y in k.plan(l)))
