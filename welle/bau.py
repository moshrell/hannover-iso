"""Vorschau der Leinewelle als eine Datei: python3 welle/bau.py <ziel.html> [../kravets-site]   (Kartenausschnitt aus den fertigen Kacheln der Website)"""
import sys,os,base64,cv2,numpy as np
H=os.path.dirname(os.path.abspath(__file__));S=os.path.abspath(sys.argv[2] if len(sys.argv)>2 else os.path.join(H,'../../kravets-site'));z=6;X,Y,B,T=17389,11538,340,420
im=np.zeros((T*z,B*z,3),np.uint8);im[:]=(32,20,11)
for l,s in((3,.75),(4,1.5),(5,3)):
    U=512/s
    for y in range(int(Y//U),int((Y+T)//U)+1):
        for x in range(int(X//U),int((X+B)//U)+1):
            t=cv2.imread(f'{S}/public/vorschau/karte-3d/t/{l}/{x}_{y}.webp')
            if t is None: continue
            k=U*z/t.shape[1];M=np.float32([[k,0,(x*U-X)*z],[0,k,(y*U-Y)*z]]);w=cv2.warpAffine(t,M,(B*z,T*z),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);x0,y0=round((x*U-X)*z),round((y*U-Y)*z);x1,y1=round(((x+1)*U-X)*z),round(((y+1)*U-Y)*z);q=slice(max(0,y0),max(0,y1)),slice(max(0,x0),max(0,x1));im[q]=w[q]
def uri(b,m): return f'data:{m};base64,'+base64.b64encode(b).decode()
rd=lambda f:open(os.path.join(H,f),encoding='utf8').read();rb=lambda f:open(f,'rb').read()
karte=cv2.imencode('.webp',im,[cv2.IMWRITE_WEBP_QUALITY,82])[1].tobytes();h=rd('seite.html').replace('<!--SPIEL-->',rd('spiel.html'))
css=rd('welle.css')+rd('seite.css')
for f in('Geist-Regular.woff2','Geist-SemiBold.woff2'): css=css.replace(f'url({f})',f"url({uri(rb(S+'/public/fonts/'+f),'font/woff2')})")
h=h.replace('<link rel="stylesheet" href="welle.css"><link rel="stylesheet" href="seite.css">','<style>'+css+'</style>')
for f in('figur.js','spiel.js','karte.js','seite.js'): h=h.replace(f'<script src="{f}"></script>','<script>'+rd(f)+'</script>')
h=h.replace("'ausschnitt.webp'","'"+uri(karte,'image/webp')+"'")
for f in('figuren.webp','turm.webp'): h=h.replace(f"('{f}')" if f[0]=='f' else f"turm: '{f}'",("('%s')" if f[0]=='f' else "turm: '%s'")%uri(rb(os.path.join(H,f)),'image/webp'))
open(sys.argv[1],'w',encoding='utf8').write(h);print(len(karte)//1024,'KB Karte,',len(h)//1024,'KB Seite')
