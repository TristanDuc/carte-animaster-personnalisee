import sys,os
os.environ['U2NET_HOME']=os.path.abspath('models')
from rembg import new_session,remove
from PIL import Image
im=Image.open('refs/illustration.png').convert('RGB')
crop=im.crop((130,170,860,900))
W=Image.new('RGB',(1460*1,730),(90,160,90))
for i,m in enumerate(['isnet-anime','isnet-general-use']):
    r=remove(crop,session=new_session(m)); r.save(f'cut_{m}.png')
    W.paste(r,(i*730,0),r)
W.save('cmp.png')
