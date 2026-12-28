import numpy as np,cv2,math
from PIL import Image,ImageDraw,ImageFilter
b=Image.open('asm.png').convert('RGB'); a=np.array(b)
# traces : clone feuilleté + inpaint
def clone(sx,sy,dx,dy,w,h,f):
    m=np.zeros((h,w),np.float32); m[f:-f,f:-f]=1; m=cv2.GaussianBlur(m,(0,0),f/2)[...,None]
    src=a[sy:sy+h,sx:sx+w].astype(np.float32); d=a[dy:dy+h,dx:dx+w]; d[:]=(src*m+d*(1-m)).astype(np.uint8)
clone(1000,1712,1072,1715,72,130,8); clone(1000,1712,1096,1716,62,130,8)
clone(1068,1822,1068,1778,112,44,6); cv2.line(a,(1050,1780),(1184,1784),(6,5,9),4,cv2.LINE_AA)
m=np.zeros(a.shape[:2],np.uint8); m[1458:1494,1572:1632]=255; a=cv2.inpaint(a,m,7,cv2.INPAINT_TELEA)
# horloges
C=[((1195,200),57.5,65.5,8,0),((1372,195),57.5,65.5,2,30),((1552.5,190),59.5,66.5,12,0)]
for (cx,cy),rx,ry,_,_ in C:
    m=np.zeros(a.shape[:2],np.uint8); cv2.ellipse(m,(round(cx),round(cy)),(int(rx-5),int(ry-5)),0,0,360,255,-1)
    px=a[m>0]; med=np.median(px,axis=0); g=np.full_like(a,0); g[:]=med.astype(np.uint8)
    good=(np.abs(a.astype(int)-med).sum(2)<70)&(m>0); w=good.astype(np.float32)
    num=cv2.GaussianBlur(a.astype(np.float32)*w[...,None],(0,0),12); den=cv2.GaussianBlur(w,(0,0),12)[...,None]
    f=num/np.maximum(den,1e-3); mm=cv2.GaussianBlur((m/255).astype(np.float32),(0,0),1.2)[...,None]; a=(f*mm+a*(1-mm)).clip(0,255).astype(np.uint8)
b=Image.fromarray(a); S=4; o=Image.new('RGBA',(600*S,300*S)); d=ImageDraw.Draw(o); ink=(22,16,26,255)
for (cx,cy),rx,ry,h,mi in C:
    P=lambda t,r:((cx-1064+math.sin(t)*rx*r)*S,(cy-60-math.cos(t)*ry*r)*S)
    for k in range(12): d.line([P(k*math.pi/6,.72 if k%3==0 else .78),P(k*math.pi/6,.88)],fill=ink,width=(6 if k%3==0 else 3)*S)
    for t,r,w in((2*math.pi*((h%12)+mi/60)/12,.46,8),(2*math.pi*mi/60,.68,5)): d.line([P(t+math.pi,.12),P(t,r)],fill=ink,width=w*S)
    x,y=P(0,0); d.ellipse([x-6*S,y-6*S,x+6*S,y+6*S],fill=ink)
o=o.resize((600,300),Image.LANCZOS); b.paste(o,(1064,60),o)
# craie
rng=np.random.default_rng(3); t=Image.open('ov_board.png').filter(ImageFilter.GaussianBlur(.7)); n=cv2.GaussianBlur(rng.random((2496,1664)).astype(np.float32),(0,0),1.1); n=(n-n.min())/(n.max()-n.min())
al=np.array(t.getchannel('A'))*np.clip((n-.2)*4,.62,.96); base=np.array(b)
head=np.array(Image.new('L',b.size,255)); t.putalpha(Image.fromarray(al.astype(np.uint8))); b.paste(t,(0,0),t)
p=Image.open('ov_plate.png'); b.paste(p,(0,0),p)
a=np.array(b); sp=np.array(Image.open('sp.png').convert('RGB'))
for i,q in enumerate([[(78,446),(804,526),(804,676),(82,596)],[(62,644),(798,716),(799,846),(64,778)],[(62,810),(788,884),(792,1046),(64,960)]]):
    K=4; dst=np.float32([((x/4)*K,(y/4)*K) for x,y in q]); M=cv2.getPerspectiveTransform(np.float32([(0,0),(740,0),(740,160),(0,160)]),dst)
    w=cv2.warpPerspective(sp[i*160:i*160+160],M,(400*K,280*K)); k=cv2.warpPerspective(np.full((160,740),255,np.uint8),M,(400*K,280*K))
    w=cv2.resize(w,(400,280),interpolation=cv2.INTER_AREA).astype(float); k=cv2.resize(k,(400,280),interpolation=cv2.INTER_AREA)[...,None]/255
    lit=np.linspace(.72,.86,400)[None,:,None]*np.array([.98,.95,1.0]); R=a[1590:1870,580:980]; R[:]=(w*lit*k+R*(1-k)).clip(0,255).astype(np.uint8)
b=Image.fromarray(a); b.save('final.png')
W=Image.new('RGB',(1964,1600)); W.paste(b.crop((580,1590,980,1870)).resize((1000,700)),(0,900)); W.paste(b.crop((1000,560,1500,960)).resize((875,700)),(1050,900)); W.paste(b.crop((1064,60,1664,660)).resize((900,900)),(0,0)); W.paste(b.crop((950,1400,1664,2001)).resize((1064,900)),(900,0)); W.save('d.png')
b.resize((832,1248),Image.LANCZOS).save('prev.png')
