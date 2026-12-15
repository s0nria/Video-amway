"""python3 bg.py rakaman.mp4 out.mp4 — rakaman latar video 1 trendy (20 s), zoom tolak masuk per klip."""
import subprocess,sys
V,O=sys.argv[1],sys.argv[2]
# [mula sumber, tempoh, crop_y, zoom_akhir]; jumlah 20 s
C=[[0.4,3.0,0,1.08],[14.0,3.5,0,1.10],[1.6,3.0,0,1.0],[42.6,4.0,300,1.08],[58.6,3.0,300,1.08],[64.5,3.5,300,1.06]]
ins=[];fc=[]
for i,(s,d,y,z) in enumerate(C):
    ins+=['-ss',str(s),'-t',str(d),'-i',V]
    fc.append(f"[{i}:v]crop=1080:1920:0:{y},setsar=1,fps=30,trim=duration={d},setpts=PTS-STARTPTS,"
              f"scale=w='trunc(1080*(1+{z-1}*t/{d})/2)*2':h=-2:eval=frame,crop=1080:1920[c{i}]")
fc.append(''.join(f'[c{i}]' for i in range(len(C)))+f"concat=n={len(C)}:v=0:a=0".replace('v=0','v=1')+'[o]')
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fc),'-map','[o]','-c:v','libx264','-crf','16','-preset','fast',O],check=True)
