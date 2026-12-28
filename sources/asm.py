import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
b=Image.open('e4.png').resize((1664,2496),Image.LANCZOS)
a=np.array(b); m=np.zeros(a.shape[:2],np.uint8); m[1722:1850,1060:1136]=255
b=Image.fromarray(cv2.inpaint(a,m,9,cv2.INPAINT_TELEA))
def paste(src,box,poly,f):
    x,y,w=box; s=Image.open(src).convert('RGB').resize((w,w),Image.LANCZOS)
    mk=Image.new('L',(w,w),0); ImageDraw.Draw(mk).polygon([(p*w/650,q*w/650) for p,q in poly],fill=255)
    b.paste(s,(x,y),mk.filter(ImageFilter.GaussianBlur(f)))
# tête : contour large dans le fauteuil sombre
paste('F41.png',(900,540,640),[(175,190),(230,125),(290,95),(370,112),(440,165),(478,235),(462,262),(455,330),(425,380),(400,430),(385,465),(300,480),(235,480),(205,400),(190,300),(165,300),(150,240)],5)
paste('G52.png',(1120,1380,544),[(12,270),(200,190),(260,120),(480,110),(650,110),(650,640),(12,640)],9)
b.save('asm.png')
b.crop((880,0,1664,784)).save('c1.png'); b.crop((880,520,1664,1304)).save('c2.png'); b.crop((980,1340,1664,2024)).resize((784,784)).save('c3.png')
W=Image.new('RGB',(2352,784))
for i in(1,2,3): W.paste(Image.open(f'c{i}.png'),((i-1)*784,0))
W.save('sheet.png')
