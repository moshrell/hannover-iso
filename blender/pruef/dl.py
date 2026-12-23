# dl.py name "x,y,z,R,az_lokal,el" … : Blick auf Modellpunkt (Modell-System; az_lokal: 0 = von +x, 90 = von +y (Süd), -90 = von Nord)
import sys; sys.path.insert(0,'/home/claude/hannover-iso/blender/pruef'); from dv import *
n=sys.argv[1]; O=[]; k=lade(n)[0]; phi=k['phi']; W=1000 if len(sys.argv)==3 else 800
for q in sys.argv[2:]:
    x,y,z,R,a,e=[float(t) for t in q.split(',')]; X=x*math.cos(phi)-y*math.sin(phi); Y=-(x*math.sin(phi)+y*math.cos(phi)); az=-(a+math.degrees(phi)); O.append(bild(n,az,e,(X,Y,z),R,W=W))
if len(O)%2 and len(O)>1: O.append(O[0]*0)
cv2.imwrite(os.environ.get('AUS','/tmp')+'/dl.jpg',np.vstack([np.hstack(O[i:i+2]) for i in range(0,len(O),2)]) if len(O)>1 else O[0],[1,88])
