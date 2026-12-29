"""Zeichenrechteck jedes Wahrzeichens im Weltbild und überbaute OSM-Häuser aus den 3D-Paketen → blender/box.json (für karte.py, pyramide.py, bau.umgebung)."""
import json,gzip,base64,numpy as np,glob,os,sys,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import shapely.geometry as sg, shapely.ops as so
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
def lies(n):
    k=json.load(open(f'{R}blender/web/pakete/k_{n}.json')); h=k['kopf']; d=gzip.decompress(base64.b64decode(k['b'])); N=h['n']; q=np.frombuffer(d,np.uint16,N*3).reshape(-1,3).astype(float)/65535*h['sk']+h['lo']; o=N*6
    # Normalen 3 B, UV 4 B, Licht 3+3, Material 3
    nb=3*N; uv=4*N; mo=o+nb+uv+6*N; M=np.frombuffer(d,np.uint8,N*3,mo).reshape(-1,3)[:,0]&127; IX=__import__('indizes').lies(d,mo+3*N,h); return h,q,M,IX
if __name__=='__main__':
    import bau
    nur=sys.argv[1:]; alt=json.load(open(R+'blender/box.json')) if nur else {'box':{},'weg':[],'uhren':[]}      # python3 blender/box.py <name …>: nur diese Gebäude ergänzen, die übrigen Pakete müssen nicht da sein
    m=bau.mitte(); C30=math.cos(math.radians(30)); box=alt['box']; H=[]; weg=alt['weg']; uhren=[u for u in alt['uhren'] if u['n'] not in nur]
    for i_,b in enumerate(m['b']):
        p=np.array(b[0],float).reshape(-1,2)
        if len(p)>2: g=sg.Polygon(p).buffer(0); H.append((g,i_))
    from shapely.strtree import STRtree; T=STRtree([g for g,_ in H])
    for f in sorted(glob.glob(R+'blender/web/pakete/k_*.json')):
        n=os.path.basename(f)[2:-5]
        if nur and n not in nur: continue
        h,q,M,IX=lies(n); nam=[x[0] for x in h['mats']]; gut=np.array([x not in ('boden',) for x in nam])[M]
        gut&=(n!='beginenturm')|(np.hypot(q[:,0],q[:,1])<8); d=json.load(open(f'{R}blender/out/{n}.json')); hz=bau.hoch(n); P=q*[1,-1,1]+[d['cx'],d['cy'],0]; P0=P[gut]+[0,0,hz]; u=(P0[:,0]-P0[:,1])*C30; v=(P0[:,0]+P0[:,1])/2-P0[:,2]; box[n]=[float(u.min()),float(v.min()),float(u.max()),float(v.max())]
        for a,b in zip(h.get('uhr',[])[::2],h.get('uhr',[])[1::2]):      # Zeiger auf der Karte: Lage, Richtungen, Längen (nur Zifferblätter, die zum Betrachter zeigen; F spiegelt y, darum cross(wm,um) statt cross(um,wm))
            F=lambda v: np.array([v[0],-v[1],v[2]]); c=F(a[1])+[d['cx'],d['cy'],hz]; uh,wh,um,wm=F(a[2]),F(a[3]),F(b[2]),F(b[3]); nn=np.cross(wm,um); L=float(np.linalg.norm(um)); pr=lambda v: [(v[0]-v[1])*C30,(v[0]+v[1])/2-v[2]]
            if nn[0]+nn[1]<=.1*np.linalg.norm(nn): continue
            U=pr(um/L); W=pr(-wm/np.linalg.norm(wm)); K=pr(c); uhren.append({'n':n,'m':[round(float(x),4) for x in (*U,*W,*K)],'x':0,'y':0,'h':round(float(np.linalg.norm(uh)),2),'l':round(L,2),'w':round(L*.2,3),'c':'rgb(255,214,130)' if a[4] else 'rgb(44,34,20)'})
        tr=P[IX]; z=tr[:,:,2].max(1); ok=(z>3.5)&gut[IX[:,0]]; a=np.abs(np.cross(tr[:,1]-tr[:,0],tr[:,2]-tr[:,0])[:,2])/2; ok&=a>.02;       # auch kleine Flächen: sonst fehlt eine fein geteilte Kuppel, und das OSM-Haus bleibt darin stehen (Leibniztempel)
        F=so.unary_union([sg.Polygon(t[:,:2]).buffer(.02) for t in tr[ok]]) if ok.sum() else sg.Polygon()
        for i in T.query(F):
            g,b=H[i]; ar=g.intersection(F).area
            if ar>.42*g.area and n!='beginenturm' and b not in weg: weg.append(b)
            if ar>12: c=g.centroid; ph=d['phi']; dx,dy=c.x-d['cx'],c.y-d['cy']; print(n,'überlappt Haus %.0f von %.0f m²'%(ar,g.area),'lokal (%.0f, %.0f)'%(dx*math.cos(ph)+dy*math.sin(ph),-dx*math.sin(ph)+dy*math.cos(ph)))
    json.dump({'box':box,'weg':weg,'uhren':uhren},open(R+'blender/box.json','w')); print(len(box),'Rechtecke, weg:',weg)
