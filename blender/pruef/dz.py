import sys; sys.path.insert(0,'/home/claude/hannover-iso/blender/pruef'); from dv import *
# dz.py [-n Ausschnitte] name... : größte rote Flecken, je als Vergrößerung → /tmp/dz.jpg
a=sys.argv[1:]; K=12
if a[0]=='-n': K=int(a[1]); a=a[2:]
AL=[]
for n in a:
    k,P,J,M=lade(n); bo=([m[0] for m in k['mats']]+['boden']).index('boden'); Q=P[M!=bo]; c0=(Q.min(0)+Q.max(0))/2; R=float(np.linalg.norm(Q.max(0)-Q.min(0))/2); C=[]; W=900
    for i in range(16):
        az,el=i*22.5+9,(8,30)[i%2]; im=bild(n,az,el,W=W,nur=True); m=((im[...,2]==255)&(im[...,1]==0)&(im[...,0]==0)).astype(np.uint8); g=cv2.dilate(m,np.ones((5,5),np.uint8)); z,l,st,ce=cv2.connectedComponentsWithStats(g)
        for j in range(1,z):
            w=int((m*(l==j)).sum())*(2*R/W)**2
            if w<.05: continue
            x,y=ce[j]; A,e=math.radians(az),math.radians(el); d=-np.array([math.cos(A)*math.cos(e),math.sin(A)*math.cos(e),math.sin(e)]); u=np.cross(d,[0,0,1.]); u/=np.linalg.norm(u); v=np.cross(u,d); q=c0+u*((x/(W-1))*2-1)*R+v*(1-(y/(W-1))*2)*R; C.append((w,az,el,q))
    C.sort(key=lambda t:-t[0]); D=[]
    for t in C:
        if all(np.linalg.norm(np.cross(t[3]-o[3],[0,0,1])) > 2.5 or abs(t[1]-o[1])>50 for o in D): D.append(t)
    print(n,'Flecken',len(C),'Summe m² %.2f'%sum(t[0] for t in C)); AL+=[(t[0],n,*t[1:]) for t in D]
AL.sort(key=lambda t:-t[0]); O=[]
for w,n,az,el,q in AL[:K]:
    r=max(2.2,min(12,R*.16)); im=bild(n,az,el,q,r,W=440).copy(); cv2.putText(im,f'{n[:12]} {w:.2f} az{az:.0f} el{el}',(6,16),0,.45,(255,255,255),1); O.append(im)
while len(O)%4: O.append(np.zeros((440,440,3),np.uint8))
if O: cv2.imwrite(os.environ.get('AUS','/tmp')+'/dz.jpg',np.vstack([np.hstack(O[i:i+4]) for i in range(0,len(O),4)]),[1,85])
