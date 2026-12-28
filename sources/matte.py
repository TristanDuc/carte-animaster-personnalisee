import numpy as np
from PIL import Image,ImageFilter
a=np.minimum(*[np.array(Image.open(f'cut_{m}.png').getchannel('A')).astype(float) for m in('isnet-anime','isnet-general-use')])[:514]
rgb=Image.open('up4.png').crop((0,0,2920,2056))
A=Image.fromarray(a.astype('uint8')).resize((2920,2056),Image.LANCZOS).filter(ImageFilter.GaussianBlur(2))
A=np.array(A).astype(float); A=((A-95)/(225-95)).clip(0,1)*255
rgb.putalpha(Image.fromarray(A.astype('uint8')))
rgb.resize((2190,1542),Image.LANCZOS).save('bust.png')
