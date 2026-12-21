"""python3 bg.py rakaman.mp4|- out.mp4 [klip.json] — rakaman latar Gaya F, zoom tolak masuk per klip.
klip.json: [[(fail,) mula_sumber, tempoh_output, crop_y, zoom_akhir, (laju)], ...]; laju < 1 = perlahan."""
import subprocess,sys,json
V,O=sys.argv[1],sys.argv[2]
C=json.load(open(sys.argv[3])) if len(sys.argv)>3 else \
  [[0.4,3.0,0,1.08],[14.0,3.5,0,1.10],[1.6,3.0,0,1.0],[42.6,4.0,300,1.08],[58.6,3.0,300,1.08],[64.5,3.5,300,1.06]]  # video 1
ins=[];fc=[]
for i,c in enumerate(C):
    src=V
    if isinstance(c[0],str): src,c=c[0],c[1:]
    s,d,y,z=c[:4]; sp=c[4] if len(c)>4 else 1.0
    ins+=['-ss',str(s),'-t',str(d*sp+0.1),'-i',src]
    fc.append(f"[{i}:v]crop=1080:1920:0:{y},setsar=1,setpts=(PTS-STARTPTS)/{sp},fps=30,trim=duration={d},setpts=PTS-STARTPTS,"
              f"scale=w='trunc(1080*(1+{z-1}*t/{d})/2)*2':h=-2:eval=frame,crop=1080:1920[c{i}]")
fc.append(''.join(f'[c{i}]' for i in range(len(C)))+f"concat=n={len(C)}:v=1:a=0[o]")
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fc),'-map','[o]','-c:v','libx264','-crf','16','-preset','fast',O],check=True)
