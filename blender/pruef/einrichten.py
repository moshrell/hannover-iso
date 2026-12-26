"""Arbeitsplatz nach frischem Klon: blender/out und blender/web/pakete aus den fertigen Dateien der Website (../kravets-site) zurückholen, Betrachterseite nach blender/web und /tmp/schnell. Aufruf über einrichten.sh."""
import json,struct,base64,glob,os,shutil
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/';S=os.path.abspath(R+'../kravets-site/public/vorschau/karte-3d')+'/'
t=open(R+'data/mitte.js',encoding='utf8').read();D=json.loads(t[t.index('window.MITTE=')+13:].rstrip().rstrip(';'));G=json.load(open(R+'data/gehrden.json'))
os.makedirs(R+'blender/out',exist_ok=True);os.makedirs(R+'blender/web/pakete',exist_ok=True)
for n,l in {**D['lm'],**G['lm']}.items():
    f=f'{R}blender/out/{n}.json'
    if os.path.exists(R+f'blender/modelle/{n}.py') and not os.path.exists(f): json.dump({'name':n,**l,'h':20,'items':[]},open(f,'w'))
for f in glob.glob(S+'m/*.bin'):
    b=open(f,'rb').read();k=struct.unpack('<I',b[:4])[0];h=json.loads(b[4:4+k]);r=b[4+k:];p=h.pop('teile',None)
    if p:
        q=[];o=0
        for x in p:q.append(r[o:o+x]);o+=x
    else:q=[r]
    n=os.path.basename(f)[:-4];json.dump({'kopf':h,'b':base64.b64encode(q[0]).decode(),**({'l':[base64.b64encode(x).decode() for x in q[1:]]} if p else {})},open(f'{R}blender/web/pakete/k_{n}.json','w'),separators=(',',':'))
for z in (R+'blender/web/','/tmp/schnell/'):
    shutil.copy(R+'blender/drei.html',z)
    for x in('tex_d.webp','tex_n.webp'):shutil.copy(S+x,z)
    if os.path.lexists(z+'dreid.js'):os.remove(z+'dreid.js')
    os.symlink(R+'blender/dreid.js',z+'dreid.js')
print(len(os.listdir(R+'blender/out')),len(os.listdir(R+'blender/web/pakete')))
