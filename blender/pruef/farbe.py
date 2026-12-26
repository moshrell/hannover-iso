# Materialfarben/Belichtung aus lichtplan in fertige Pakete übernehmen (ohne neues Einbrennen)
import sys,json;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__))));import licht
for n in sys.argv[1:]:
    f=f'{__import__('os').path.dirname(licht.__file__)}/web/pakete/k_{n}.json';j=json.load(open(f));k=j['kopf']
    for m in k['mats']:
        c=licht.FARBE.get(n,{}).get(m[0])
        if c:print(n,m[0],m[1],'->',c);m[1]=list(c)
    if n in licht.EXP:k['exp']=licht.EXP[n]
    json.dump(j,open(f,'w'),separators=(',',':'))
