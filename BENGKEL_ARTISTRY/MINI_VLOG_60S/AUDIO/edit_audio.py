import numpy as np, soundfile as sf, noisereduce as nr, sys
a,sr=sf.read('asal48.wav',dtype='float32')
noise=a[int(2.3*sr):int(5.9*sr)]
clean=nr.reduce_noise(y=a,sr=sr,y_noise=noise,stationary=True,prop_decrease=0.95,n_fft=2048)
clean=nr.reduce_noise(y=clean,sr=sr,stationary=False,prop_decrease=0.6,n_fft=2048)
keep=[(15.85,19.6),(20.75,28.45),(48.1,50.35),(55.6,73.5),(74.2,86.8),(88.2,103.3),(104.1,107.8),(108.2,113.95)]
f=int(sr*0.02)
def db(x): return 20*np.log10(np.sqrt(np.mean(x**2))+1e-9)
MAXP=float(sys.argv[1]) if len(sys.argv)>1 else 0.22
def fade(x,ms=15):
  n=min(int(sr*ms/1000),len(x)//2); r=np.linspace(0,1,n); x=x.copy(); x[:n]*=r; x[-n:]*=r[::-1]; return x
parts=[np.zeros(int(sr*0.15),'float32')]
for k,(s,e) in enumerate(keep):
  seg=clean[int(s*sr):int(e*sr)]
  thr=max(db(seg)-22,-50)
  quiet=np.array([db(seg[i:i+f])<thr for i in range(0,len(seg)-f,f)])
  # trim depan/belakang
  idx=np.where(~quiet)[0]; st=max(idx[0]-4,0); en=min(idx[-1]+8,len(quiet))
  i=st; out=[]
  while i<en:
    if quiet[i]:
      j=i
      while j<en and quiet[j]: j+=1
      run=(j-i)*0.02
      if run>MAXP:
        keepn=int(MAXP/0.02)//2
        out.append(seg[i*f:(i+keepn)*f]*np.linspace(1,0,keepn*f)); out.append(np.zeros(int(sr*0.04),'float32'))
        out.append(seg[(j-keepn)*f:j*f]*np.linspace(0,1,keepn*f))
      else: out.append(seg[i*f:j*f])
      i=j
    else:
      j=i
      while j<en and not quiet[j]: j+=1
      out.append(seg[i*f:j*f]); i=j
  parts.append(fade(np.concatenate(out))); parts.append(np.zeros(int(sr*0.38),'float32'))
o=np.concatenate(parts); sf.write('vo_edit2.wav',o,sr); print('tempoh',round(len(o)/sr,2))
