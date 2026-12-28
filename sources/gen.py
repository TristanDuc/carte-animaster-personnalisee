import torch,sys,time,json,gc,os
from PIL import Image
from diffusers import Flux2KleinPipeline
torch.set_num_threads(4)
cfg=json.load(open(sys.argv[1])); D='k4'; t0=time.time()
def log(*a): print(round(time.time()-t0),*a,flush=True)
if cfg.get('prompts'):
    p=Flux2KleinPipeline.from_pretrained(D,transformer=None,vae=None,torch_dtype=torch.bfloat16)
    with torch.no_grad():
        for n,t in cfg['prompts'].items():
            e=p.encode_prompt(prompt=t,device='cpu',num_images_per_prompt=1); torch.save(e[0],f'emb_{n}.pt'); log('emb',n,e[0].shape)
    del p; gc.collect()
p=Flux2KleinPipeline.from_pretrained(D,text_encoder=None,tokenizer=None,torch_dtype=torch.bfloat16); log('loaded')
for j in cfg['jobs']:
    im=[Image.open(r).convert('RGB') for r in j.get('refs',[])] or None
    s=time.time()
    r=p(image=im,prompt_embeds=torch.load(f"emb_{j['p']}.pt"),width=j['w'],height=j['h'],num_inference_steps=j.get('steps',4),guidance_scale=1.0,generator=torch.Generator().manual_seed(j['seed'])).images[0]
    r.save(j['out']); log(j['out'],round(time.time()-s),'s')
