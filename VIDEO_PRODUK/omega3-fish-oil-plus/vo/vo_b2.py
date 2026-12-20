"""python3 vo/vo_b2.py mula tamat -> vo/vo_B2.wav (VO tambahan Rutin mudah + CTA video B)."""
import subprocess,re,sys
src='vo/vo_B2_asal.mp3'; a,b=float(sys.argv[1]),float(sys.argv[2])
o=subprocess.run(['ffmpeg','-v','info','-ss',str(a),'-to',str(b),'-i',src,'-af','silencedetect=n=-40dB:d=0.3','-f','null','-'],capture_output=True,text=True).stderr
ev=[(m.group(1),float(m.group(2))) for m in re.finditer(r'silence_(start|end): ([\d.]+)',o)]
segs=[];cur=0.0
for k,t in ev:
    if k=='start':
        if t-cur>0.25: segs.append((a+cur,a+t))
    else: cur=t
if not ev or ev[-1][0]=='end':
    if b-a-cur>0.25: segs.append((a+cur,b))
fc=[];t=0;tl=[]
for i,(s0,e0) in enumerate(segs):
    s=max(a,s0-0.12);e=min(b,e0+0.3);d=e-s
    fc.append(f"[0:a]atrim={s:.3f}:{e:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st={d-0.08:.3f}:d=0.08,apad=pad_dur=0.2[a{i}]")
    tl.append((round(t,2),round(t+d,2))); t+=d+0.2
fc.append(''.join(f'[a{i}]' for i in range(len(segs)))+f"concat=n={len(segs)}:v=0:a=1,highpass=f=80,afftdn=nf=-30[o]")
subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-filter_complex',';'.join(fc),'-map','[o]','-ar','44100','/tmp/b2raw.wav'],check=True)
m=float(re.search(r'mean_volume: (-?[\d.]+)',subprocess.run(['ffmpeg','-v','info','-i','/tmp/b2raw.wav','-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr).group(1))
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/b2raw.wav','-af',f'volume={-17-m:.2f}dB,alimiter=limit=0.84:level=disabled','-ac','2','vo/vo_B2.wav'],check=True)
print(segs,tl,round(t,2))
