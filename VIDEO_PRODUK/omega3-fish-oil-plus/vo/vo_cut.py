# Sama titik potong seperti versi asal (supaya kad kekal selari), tetapi: hujung ayat dipanjangkan 0.3 s,
# fade 40/60 ms setiap potongan (tiada klik), bunyi pendek bukan suara diganti senyap, tiada loudnorm dinamik.
import subprocess,re,sys,json
src=sys.argv[1]
def peak(a,b):
    o=subprocess.run(['ffmpeg','-v','info','-ss',str(a),'-to',str(b),'-i',src,'-af','astats=metadata=0','-f','null','-'],capture_output=True,text=True).stderr
    m=re.findall(r'Peak level dB: (-?[\d.]+|-inf)',o); return float(m[-1]) if m and m[-1]!='-inf' else -99
def speech(a,b):
    o=subprocess.run(['ffmpeg','-v','info','-ss',str(a),'-to',str(b),'-i',src,'-af','silencedetect=n=-35dB:d=0.3','-f','null','-'],capture_output=True,text=True).stderr
    ev=[(m.group(1),float(m.group(2))) for m in re.finditer(r'silence_(start|end): ([\d.]+)',o)]
    segs=[];cur=0.0;dur=b-a
    for k,t in ev:
        if k=='start':
            if t-cur>0.15: segs.append((cur,t))
        else: cur=t
    if dur-cur>0.15 and (not ev or ev[-1][0]=='end'): segs.append((cur,dur))
    return [(a+s,a+e) for s,e in segs]
rep={}
for name,a,b in [('B',0,27.0),('C',25.0,63.22)]:
    segs=speech(a,b); fc=[];labs=[];info=[]
    for i,(s0,e0) in enumerate(segs):
        s=max(a,s0-0.12); e=min(b,e0+0.30); d=e-s; gap=max(0.0,0.2+0.24-(e-s0+0.12)-(0) ) if False else 0.02
        d_keep=(e0+0.12)-(s0-0.12)+0.2  # tempoh asal termasuk jeda
        pk=peak(s0,e0); voice=pk>-12 and (e0-s0)>0.25
        if voice:
            fc.append(f"[0:a]atrim={s:.3f}:{e:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st={d-0.08:.3f}:d=0.08,apad=whole_dur={max(d,d_keep):.3f}[a{i}]")
        else:
            fc.append(f"anullsrc=r=44100:cl=mono,atrim=0:{d_keep:.3f}[a{i}]")
        labs.append(f"[a{i}]"); info.append([round(s0,2),round(e0,2),round(pk,1),voice])
    fc.append(''.join(labs)+f"concat=n={len(segs)}:v=0:a=1,aformat=sample_rates=44100:channel_layouts=mono,highpass=f=80,afftdn=nf=-30[o]")
    tmp=f'/tmp/vo/raw3_{name}.wav'
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-filter_complex',';'.join(fc),'-map','[o]','-ar','44100',tmp],check=True)
    o=subprocess.run(['ffmpeg','-v','info','-i',tmp,'-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr
    mx=float(re.search(r'max_volume: (-?[\d.]+)',o).group(1)); mean=float(re.search(r'mean_volume: (-?[\d.]+)',o).group(1))
    g=-17-mean
    subprocess.run(['ffmpeg','-v','error','-y','-i',tmp,'-af',f'volume={g:.2f}dB,alimiter=limit=0.84:attack=5:release=60:level=disabled','-ac','2',f'/tmp/vo/vo3_{name}.wav'],check=True)
    rep[name]={'segs':info,'gain':round(g,1)}
print(json.dumps(rep))
