import ncnn,numpy as np,sys
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
W,H,T,P=730,530,122,10
im=np.array(Image.open('refs/illustration.png').convert('RGB').crop((130,170,860,700)))
pad=np.pad(im,((P,P+T),(P,P+T),(0,0)),mode='reflect')
def job(a):
    x,y=a; src=pad[y:y+T+2*P,x:x+T+2*P]; t=np.ascontiguousarray(src.astype(np.float32).transpose(2,0,1)/255)
    ref=np.array(Image.fromarray(src).resize((4*(T+2*P),)*2,Image.BICUBIC)).astype(float)
    for k in range(4):
        net=ncnn.Net(); net.opt.num_threads=1; net.opt.use_vulkan_compute=False
        net.opt.use_fp16_arithmetic=False; net.opt.use_fp16_storage=False; net.opt.use_fp16_packed=False; net.opt.use_bf16_storage=False
        if k: net.opt.use_packing_layout=False; net.opt.use_winograd_convolution=False
        net.load_param('esr/models/realesrgan-x4plus-anime.param'); net.load_model('esr/models/realesrgan-x4plus-anime.bin')
        m=ncnn.Mat(t).clone(); ex=net.create_extractor(); ex.input('data',m); _,om=ex.extract('output')
        o=(np.array(om,copy=True).clip(0,1)*255).round().transpose(1,2,0); d=abs(o-ref).mean()
        if d<9: break
    else: raise SystemExit(f'bad tile {x},{y} {d}')
    return x,y,o[4*P:4*(P+T),4*P:4*(P+T)].astype(np.uint8),k,d
if __name__=='__main__':
    import time; s=time.time()
    out=np.zeros(((H+T)*4,(W+T)*4,3),np.uint8)
    with ProcessPoolExecutor(4) as e:
        for x,y,o,k,d in e.map(job,[(x,y) for y in range(0,H,T) for x in range(0,W,T)]):
            out[y*4:y*4+T*4,x*4:x*4+T*4]=o; print(x,y,"try",k,"diff",round(d,1),round(time.time()-s),flush=True)
    Image.fromarray(out[:H*4,:W*4]).save('up4.png'); print('done')
