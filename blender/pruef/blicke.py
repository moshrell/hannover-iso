"""40 feste Nahblicke (5–12 m) je Gebäude für paar.mjs → /tmp/blicke.json: python3 blender/pruef/blicke.py <name> …   (Pakete aus blender/web, sonst WEB_AUS). Vorher/nachher mit denselben Blicken messen."""
import sys,json,math,numpy as np;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__))))
from dicht import *
R={}
for n in sys.argv[1:]:
    k,P,J,M=lade(n);T=P[J].astype(np.float32);S=rs.EmbreeScene();TriangleMesh(S,T);c=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);A=np.linalg.norm(c,axis=1)/2;N=c/np.maximum(A[:,None]*2,1e-9);z=np.random.default_rng(4);w=np.minimum(A,1.5)*(np.abs(N[:,2])<.5)*(T[:,:,2].mean(1)>.3);V=[]
    for i in z.choice(len(T),6000,p=w/w.sum()):
        t=T[i].mean(0)
        if any(np.linalg.norm(t-v[4:7])<3 for v in V):continue
        for s in(1,-1):
            yaw=math.atan2(N[i,1]*s,N[i,0]*s)+z.uniform(-.7,.7);pit=z.uniform(-.05,.45);D=z.uniform(5,12);e=np.array([math.cos(yaw)*math.cos(pit),math.sin(yaw)*math.cos(pit),math.sin(pit)]);o=t+e*D
            if o[2]<.8:continue
            q=(t+e*.02).astype(np.float32)[None];
            if S.run(q,e.astype(np.float32)[None])[0]<0:V.append([yaw,pit,D,0,*map(float,t)]);break
        if len(V)>=40:break
    R[n]=V;print(n,len(V))
json.dump(R,open('/tmp/blicke.json','w'))
