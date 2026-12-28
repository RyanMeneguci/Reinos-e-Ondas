"""Recorta uma imagem do Flow com fundo azul chapado e salva em assets/.
Uso: python tools/art/recorta.py imagem.jpg nome   -> assets/nome.webp e assets/nome2.webp (espelhada)
Imprime a linha do TM (h e yl) para colar no index.html."""
import cv2,numpy as np,sys,pathlib
A=pathlib.Path(__file__).resolve().parents[2]/'assets'
src,name=sys.argv[1],sys.argv[2]
im=cv2.imread(src);im=cv2.resize(im,(1920,1080),interpolation=cv2.INTER_LANCZOS4)
b,g,r=[im[:,:,i].astype(np.int32) for i in range(3)]
k=b-np.maximum(r,g)
a0=cv2.erode(np.clip(255-(k-60)*255//120,0,255).astype(np.uint8),np.ones((3,3),np.uint8))
ys,xs=np.where(a0>128);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
a=cv2.erode(np.clip(255-(k-25)*255//80,0,255).astype(np.uint8),np.ones((2,2),np.uint8))
dc=im.copy();dc[:,:,0]=np.minimum(im[:,:,0],np.maximum(im[:,:,1],im[:,:,2]))
c=cv2.merge([*cv2.split(dc[y0:y1,x0:x1]),a[y0:y1,x0:x1]])
H=round(c.shape[0]*320/c.shape[1]);o=cv2.resize(c,(320,H),interpolation=cv2.INTER_AREA)
cv2.imwrite(str(A/f'{name}.webp'),o,[cv2.IMWRITE_WEBP_QUALITY,90])
cv2.imwrite(str(A/f'{name}2.webp'),cv2.flip(o,1),[cv2.IMWRITE_WEBP_QUALITY,90])
h=H/320;print(f"{name}:{{h:{h:.4f},yl:{h-.3672:.4f}}}",'w',x1-x0)
