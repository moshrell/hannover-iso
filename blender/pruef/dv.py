import sys; sys.path.insert(0,'/home/claude/hannover-iso/blender'); from dicht import *; import cv2
# dv.py name az el [x y z R] ... -> /tmp/dv.jpg ; rot = Innenraum sichtbar. az im Paket-System, Zentrum im Paket-System
CA={}
def hol(n):
    if n not in CA: CA.clear(); k,P,J,M=lade(n); T=P[J]; S=rs.EmbreeScene(); m=TriangleMesh(S,T); CA[n]=(k,P,J,M,T,S,m)
    return CA[n]
def bild(n,az,el,c=None,R=None,W=900,nur=False):
    k,P,J,M,T,S,_=hol(n); nam=[m[0] for m in k['mats']]; bo=(nam+['boden']).index('boden'); Q=P[M!=bo]
    if c is None: c=(Q.min(0)+Q.max(0))/2
    c=np.array(c,float)
    if R is None: R=float(np.linalg.norm(Q.max(0)-Q.min(0))/2)
    az,e=math.radians(az),math.radians(el); d=-np.array([math.cos(az)*math.cos(e),math.sin(az)*math.cos(e),math.sin(e)]); u=np.cross(d,[0,0,1.]); u/=np.linalg.norm(u); v=np.cross(u,d)
    g=np.linspace(-R,R,W); X,Y=np.meshgrid(g,-g); O=(c-d*500+X[...,None]*u+Y[...,None]*v).reshape(-1,3).astype(np.float32); D=np.tile(d.astype(np.float32),(len(O),1)); r=S.run(O,D,output=1); f=r['primID']; I=np.zeros((W*W,3),np.uint8); ok=np.flatnonzero(f>=0); fi=f[ok]; nn=np.cross(T[fi,1]-T[fi,0],T[fi,2]-T[fi,0]); nn/=np.linalg.norm(nn,axis=1,keepdims=True)+1e-9; nn[(nn@d)>0]*=-1
    q=O[ok]+D[ok]*(r['tfar'][ok]-.03)[:,None]; rng=np.random.default_rng(1); kn=rng.normal(size=(90,3)); kn/=np.linalg.norm(kn,axis=1,keepdims=True); fr=np.zeros(len(q))
    ix=np.arange(len(q)); q=q.astype(np.float32)
    for h_,w in enumerate(kn):
        if h_ in ((3,6,12,24,48) if nur else (24,48)): ix=ix[fr[ix]==0]
        s=np.sign(nn[ix]@w); s[s==0]=1; fr[ix]+=S.run(q[ix],(w*s[:,None]).astype(np.float32))<0
    col=np.array([[x**(1/2.2) for x in m[1]] for m in k['mats']])[M[J[fi,0]]]; g_=(.35+.65*np.minimum(1,fr/24))[:,None]*(.6+.4*np.abs(nn@np.array([.5,.3,.8])))[:,None]; C=np.clip(col*g_*1.3*255+20,0,255); C[(fr==0)&(M[J[fi,0]]!=bo)&(q[:,2]>.3)]=[255,0,0]; I[ok]=C[:,:]; return I.reshape(W,W,3)[...,::-1]
if __name__=='__main__':
    a=sys.argv; n=a[1]; O=[]
    for q in a[2:]:
        v=[float(t) for t in q.split(',')]; O.append(bild(n,v[0],v[1],v[2:5] if len(v)>4 else None,v[5] if len(v)>5 else None))
    if len(O)%2 and len(O)>1: O.append(O[0]*0)
    cv2.imwrite(os.environ.get('AUS','/tmp')+'/dv.jpg',np.vstack([np.hstack(O[i:i+2]) for i in range(0,len(O),2)]) if len(O)>1 else O[0])
