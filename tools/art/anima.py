"""Gera a folha de animação (assets/<nome>_anim.webp) a partir do vídeo do Flow.
Uso: python tools/art/anima.py <campo|pasto|floresta|sombria|lago>
Fontes: tools/art/src/stills/<nome>_azul.jpg (lago_magenta.jpg) e tools/art/src/video/<nome>.mp4
Faz: tira ruído do vídeo, recorta, usa o PNG parado onde nada se mexe (BLEND=1), 8x10 quadros, 10 fps, 240 px.
NÃO aumente o tamanho do quadro: o iPhone fica sem memória."""
import cv2,numpy as np,sys,subprocess,os,glob,json,pathlib,tempfile
HERE=pathlib.Path(__file__).resolve().parent;A=HERE.parents[1]/'assets'
n=sys.argv[1];FPS=10;TW=240
mag=n=='lago'
src=cv2.imread(str(HERE/'src/stills'/f'{n}_{"magenta" if mag else "azul"}.jpg'))
def alpha(im):
    b,g,r=[im[:,:,i].astype(np.int32) for i in range(3)]
    k=(np.minimum(b,r)-g) if mag else (b-np.maximum(r,g))
    return np.clip(255-(k-60)*255//120,0,255).astype(np.uint8)
def despill(im):
    b,g,r=cv2.split(im)
    if mag:
        m=np.maximum(g,np.minimum(b,r)//2+g//2);return cv2.merge([np.minimum(b,np.maximum(g,r//2+g//2)),g,np.minimum(r,np.maximum(g,b//2+g//2))])
    return cv2.merge([np.minimum(b,np.maximum(r,g)),g,r])
a0=alpha(src);ys,xs=np.where(a0>128)
bx0,bx1,by0,by1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
d=tempfile.mkdtemp();os.makedirs(d,exist_ok=True);[os.remove(f) for f in glob.glob(d+'/*')]
subprocess.run(['ffmpeg','-v','error','-i',str(HERE/'src/video'/f'{n}.mp4'),'-vf',f'hqdn3d=3:2:9:7,fps={FPS},scale=1920:1080:flags=lanczos','-frames:v',str(8*FPS),f'{d}/%03d.png'],check=True)
fr=[cv2.imread(f) for f in sorted(glob.glob(d+'/*.png'))]
a1=alpha(fr[0]);ys,xs=np.where(a1>128);print(n,'static bbox',bx0,bx1,by0,by1,'video f0',xs.min(),xs.max()+1,ys.min(),ys.max()+1,len(fr))
w=bx1-bx0;mt,ms,mb=.35*w,.08*w,.04*w
X0,X1,Y0,Y1=int(bx0-ms),int(bx1+ms),int(by0-mt),int(by1+mb)
s=TW/w;OW=round((X1-X0)*s);OH=round((Y1-Y0)*s)
ST=cv2.imread(str(A/f'{n}.webp'),cv2.IMREAD_UNCHANGED)
sw=TW;sh=round(ST.shape[0]*TW/320);STs=cv2.resize(ST,(sw,sh),interpolation=cv2.INTER_AREA)
SA=np.zeros((OH,OW),np.uint8);SC=np.zeros((OH,OW,3),np.uint8)
px,py=round(ms*s),round(mt*s);hh=min(sh,OH-py);ww=min(sw,OW-px)
SA[py:py+hh,px:px+ww]=STs[:hh,:ww,3];SC[py:py+hh,px:px+ww]=STs[:hh,:ww,:3]
SA=cv2.erode(SA,np.ones((2,2),np.uint8))
yy,xx=np.mgrid[0:OH,0:OW];ylc=(0.3953 if n=='campo' else 0)*TW+py;sc_=TW/320.
lower=np.where(xx-px<TW/2,ylc+(xx-px)*(84*sc_)/(TW/2),ylc+(TW-(xx-px))*(84*sc_)/(TW/2))
SIDE=(SA>8)&(yy>lower+6*sc_)
DIL=cv2.dilate((SA>8).astype(np.uint8),np.ones((7,7),np.uint8))>0
out=[]
for im in fr:
    c=im[Y0:Y1,X0:X1];a=alpha(c);a[:2]=0
    dc=despill(c)
    if n=='campo':
        b_,g_,r_=[c[:,:,i].astype(np.int32) for i in range(3)]
        kk=b_-np.maximum(r_,g_);a=np.clip(255-(kk-15)*255//70,0,255).astype(np.uint8);a[:2]=0
        dc=dc.copy();dc[:,:,0]=np.minimum(dc[:,:,0],(np.minimum(dc[:,:,1],dc[:,:,2]).astype(np.int32)*3//4)).astype(np.uint8)
    if n=='sombria':
        st=a0[Y0:Y1,X0:X1]>200
        L=dc.astype(np.float32).max(2,keepdims=True)/255
        pur=np.array([235,120,185],np.float32)*np.clip(L*1.6+.25,0,1)
        k=((a<235)&~st)[...,None]
        dc=np.where(k,pur,dc).astype(np.uint8)
    o=cv2.resize(cv2.merge([*cv2.split(dc),a]),(OW,OH),interpolation=cv2.INTER_AREA)
    # use the clean static alpha for the tile body; keyed alpha only for effects outside it
    ins=SA>8
    oa=o[:,:,3]
    outside=np.where(DIL,0,oa) if n=='floresta' else np.zeros_like(oa)
    if n=='sombria':
        Lm=o[:,:,:3].max(2)
        outside=np.where(DIL|(Lm<200),0,np.minimum(oa,(Lm.astype(np.int32)-200)*6).clip(0,255)).astype(np.uint8)
    if n=='campo':
        ka=cv2.erode(oa,np.ones((2,2),np.uint8))
        o[:,:,3]=np.where(SIDE,SA,np.minimum(ka,np.maximum(SA,0) if False else ka))
    else:
        o[:,:,3]=np.where(ins,SA,outside)
    edge=(SA>8)&(SA<250)&(SIDE if n=='campo' else True)
    o[:,:,:3][edge]=SC[edge]
    out.append(o)
# --- static-anchored blend: crisp PNG where nothing moves, video only where it moves
if os.environ.get('BLEND','1')=='1':
    stk=np.stack([cv2.cvtColor(o[:,:,:3],cv2.COLOR_BGR2GRAY).astype(np.float32) for o in out])
    sd=stk.std(0);sd=cv2.GaussianBlur(sd,(0,0),3)
    T0,T1=float(os.environ.get('T0','5')),float(os.environ.get('T1','12'))
    m=np.clip((sd-T0)/(T1-T0),0,1);m=cv2.GaussianBlur(m,(0,0),2)
    m=np.where(SA>8,m,1.0)[...,None]
    
    for o in out:
        o[:,:,:3]=(SC.astype(np.float32)*(1-m)+o[:,:,:3].astype(np.float32)*m).astype(np.uint8)
cols=8;rows=(len(out)+cols-1)//cols
sheet=np.zeros((rows*OH,cols*OW,4),np.uint8)
for i,o in enumerate(out):sheet[i//cols*OH:(i//cols+1)*OH,i%cols*OW:(i%cols+1)*OW]=o
cv2.imwrite(os.environ.get('OUT',str(A))+f'/{n}_anim.webp',sheet,[cv2.IMWRITE_WEBP_QUALITY,int(os.environ.get('Q','90'))])
# meta in asset units (fraction of tile width W): offset of frame origin relative to static image origin
meta=dict(n=len(out),cols=cols,fw=OW,fh=OH,ox=-ms/w,oy=-mt/w,sw=OW/TW,sh=OH/TW)
print(json.dumps({n:meta}),os.path.getsize(os.environ.get('OUT',str(A))+f'/{n}_anim.webp'))
