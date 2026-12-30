"""Recorta uma imagem do Flow com fundo azul chapado e salva em assets/.
Uso: python tools/art/recorta.py imagem.jpg nome        -> assets/nome.webp e assets/nome2.webp (espelhada)
     python tools/art/recorta.py imagem.jpg nome so     -> só assets/nome.webp (peças especiais não usam a espelhada)
Imprime a linha do TM (h e yl) para colar no index.html.
O recorte mede a distância até o azul do fundo, então roxo (cristal) e azul claro (telhado, capa) ficam inteiros."""
import cv2,numpy as np,sys,pathlib
def corta(im,larg=320):
    p=im.astype(np.float32);bg=np.median(np.concatenate([p[:6].reshape(-1,3),p[-6:].reshape(-1,3)]),0)
    v=p[...,1:].max(2);d=np.abs(p-bg).max(2)
    # azul puro escurecido (sombra no fundo) também é fundo; roxo, telhado e capa têm vermelho ou verde junto
    d=np.where(p[...,0]>60,np.minimum(d,np.maximum(v/np.maximum(p[...,0],1)-.1,0)*500),d);a=np.clip((d-45)/75,0,1)
    _,lb,st,_=cv2.connectedComponentsWithStats((a>.5).astype(np.uint8));m=lb==1+st[1:,4].argmax()
    ys,xs=np.where(m);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
    a*=cv2.dilate(m.astype(np.uint8),np.ones((9,9),np.uint8))
    # beirada = perto do fundo; o miolo fica inteiro e com a cor original
    if x1-x0>420:a=cv2.erode(a,np.ones((3,3),np.uint8))
    e=round((x1-x0)/110)*2+1;beira=cv2.dilate((d<60).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(e,e)))>0
    a=np.where(beira,a,1.);c=p.copy();c[...,0]=np.where(beira,np.minimum(p[...,0],p[...,1:].mean(2)),p[...,0])
    c,a=c[y0:y1,x0:x1],a[y0:y1,x0:x1];H=round(c.shape[0]*larg/c.shape[1]);z=lambda q:cv2.resize(q,(larg,H),interpolation=cv2.INTER_AREA)
    A=z(a);C=z(c*a[...,None])/np.maximum(A,1e-3)[...,None]
    return np.dstack([np.clip(C,0,255),A*255]).round().astype(np.uint8),x1-x0
if __name__=='__main__':
    D=pathlib.Path(__file__).resolve().parents[2]/'assets';src,name=sys.argv[1],sys.argv[2]
    o,w=corta(cv2.imdecode(np.fromfile(src,np.uint8),1));q=[cv2.IMWRITE_WEBP_QUALITY,90]
    def salva(n,i):cv2.imencode('.webp',i,q)[1].tofile(str(D/n))
    salva(f'{name}.webp',o)
    if len(sys.argv)<4:salva(f'{name}2.webp',cv2.flip(o,1))
    h=o.shape[0]/320;print(f"{name}:{{h:{h:.4f},yl:{h-.3672:.4f}}}",'w',w)
