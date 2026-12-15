import cv2, numpy as np
from PIL import Image
im=cv2.imread('/mnt/user-data/uploads/bf80bbed-108494.png'); h,w=im.shape[:2]
m=np.zeros((h,w),np.uint8)
poly=np.array([(735,1124),(1086,1124),(1086,1448),(596,1448),(596,1345),(640,1300),(690,1255),(732,1212)],np.int32)
cv2.fillPoly(m,[poly],255)
# fill: use row just above mask blurred, fading to warm counter tone
ys=np.arange(h)[:,None]; xs=np.arange(w)[None,:]
top=np.array([246,234,222],float); bot=np.array([228,206,182],float)  # RGB
t=np.clip((ys-1124)/324,0,1)[...,None]
fill=top*(1-t)+bot*t
light=np.exp(-(((xs-900)/260.)**2+((ys-1230)/140.)**2))[...,None]
fill=fill+light*10
fill=np.broadcast_to(fill,(h,w,3)).copy()
fill=fill[:,:,::-1]+np.random.normal(0,1.8,(h,w,3))
mf=cv2.GaussianBlur(m,(0,0),7).astype(float)[:,:,None]/255
out=np.clip(im*(1-mf)+fill*mf,0,255).astype(np.uint8)
cv2.imwrite('clean.png',out)
# composite fish
base=Image.open('clean.png').convert('RGBA')
f=Image.open('fish.png'); bb=f.getbbox(); f=f.crop(bb)
W=440; f=f.resize((W,int(f.height*W/f.width)),Image.LANCZOS)
print(f.size)
x=1086-W+8; y=1448-f.height+4
base.alpha_composite(f,(x,y))
base.convert('RGB').save('poster_ikan.png')
base.convert('RGB').crop((520,1020,1086,1448)).save('poster_crop.png')
