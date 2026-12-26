"""Nur messen, vor dem Backen: doppelte Ebenen je Materialpaar, Flächen 1,5–10 mm auseinander, dunkle Kerne näher als 5 cm, Rest nach schnitt.py: python3 blender/pruef/doppelt.py <name> …"""
import sys,collections;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__))));from bau import *;import bau,licht,modell,schnitt,numpy as np,shapely,shapely.geometry as sg
def paare(net,lo,hi,eng=.9999):
    A=np.array(net.v,float);nam={i:n for n,i in net.mats.items()};E={}
    for fi,(f,m,sm) in enumerate(zip(net.f,net.m,net.sm)):
        if sm:continue
        q=A[list(f)];n=np.sum([np.cross(q[i]-q[0],q[i+1]-q[0]) for i in range(1,len(q)-1)],0);l=np.linalg.norm(n)
        if l<1e-7:continue
        n=n/l;n=-n if tuple(np.round(n,3))<(0,0,0) else n;E.setdefault(tuple(np.round(n,3)+0.),[]).append((float(n@q.mean(0)),fi,n))
    R=collections.Counter();O=[]
    for L in E.values():
        L.sort(key=lambda t:t[0]);d=np.array([t[0] for t in L]);n=L[0][2];u=np.cross(n,[0,0,1.] if abs(n[2])<.9 else [1.,0,0]);u/=np.linalg.norm(u);M=np.stack([u,np.cross(n,u)],1)
        P=[shapely.make_valid(sg.Polygon(A[list(net.f[t[1]])]@M)) for t in L];T=shapely.STRtree(P);a,b=T.query(P,predicate='intersects');k=(a<b);a,b=a[k],b[k];dd=np.abs(d[a]-d[b]);k=(dd>=lo)&(dd<hi);a,b=a[k],b[k]
        if not len(a):continue
        fl=shapely.area(shapely.intersection([P[x] for x in a],[P[y] for y in b]))
        for x,y,s in zip(a,b,fl):
            if s>4e-4:
                p=tuple(sorted((nam[net.m[L[x][1]]],nam[net.m[L[y][1]]])));R[p]+=s;O.append((s,p,A[list(net.f[L[x][1] if P[x].area<P[y].area else L[y][1]])].mean(0)))
    return R,O
for n in sys.argv[1:]:
    s=szene();bau.FEIN=2.6;alt=modell._lit;modell._lit=licht.fensterlicht(n) or alt;d,net=wahrzeichen(n,s.collection);modell._lit=alt
    ph=d['phi'];loc=lambda p:(round((p[0]-d['cx'])*math.cos(ph)+(p[1]-d['cy'])*math.sin(ph),1),round(-(p[0]-d['cx'])*math.sin(ph)+(p[1]-d['cy'])*math.cos(ph),1),round(p[2],1))
    R,O=paare(net,0,.0015);print('##',n,'двойных м² %.1f'%sum(R.values()),{'/'.join(k):round(v,1) for k,v in R.most_common(6)})
    for t in sorted(O,key=lambda t:-t[0])[:4]:print('    ',round(t[0],2),t[1],loc(t[2]))
    N,_=paare(net,.0015,.01);D,OD=paare(net,.0015,.05);print('   почти вплотную 1.5–10 мм: %.1f'%sum(N.values()),{'/'.join(k):round(v,1) for k,v in N.most_common(5)});dk={k:round(v,1) for k,v in D.items() if 'dark' in k and v>.3};print('   тёмное ближе 5 см:',dk)
    z=schnitt.schneide(net);R2,_=paare(net,0,.0015);print('   schnitt: %d пл., %.1f м², ядро %.1f'%z,'→ осталось %.2f'%sum(R2.values()),{'/'.join(k):round(v,2) for k,v in R2.most_common(4)},flush=True)
