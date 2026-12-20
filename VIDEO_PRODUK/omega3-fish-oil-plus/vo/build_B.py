"""Bina suara penuh video B: skrip 02 (omega 3.mp3, sehingga 23.0 s; ayat 'baca label' 25.6 s ke atas milik video C)
+ VO tambahan (vo_B2_asal.mp3, bacaan penuh 0.9-18.2 s; bahagian perlahan 7.4-10.8 s bukan suara utama dibuang).
Semua dinormalkan ke -16 LUFS. Cetak masa mula setiap segmen dalam video (termasuk anjakan 0.3 s)."""
import subprocess,re,json
A='/mnt/user-data/uploads/dd53da6c-omega_3.mp3'; B='vo/vo_B2_asal.mp3'
S=[(A,1.56,2.27),(A,2.59,4.10),(A,5.49,7.27),(A,7.71,10.42),(A,11.01,14.24),(A,14.71,20.12),(A,20.84,21.70),(A,22.0,23.0),
   (B,0.92,5.40),(B,5.77,6.75),(B,11.14,14.42),(B,14.79,18.20)]
fc=[];t=0.3;tl=[]
for i,(f,s0,e0) in enumerate(S):
    s=max(0,s0-0.12);e=e0+0.3;d=e-s; gap=0.5 if (i==8) else 0.2
    fc.append(f"[{0 if f==A else 1}:a]atrim={s:.3f}:{e:.3f},asetpts=PTS-STARTPTS,aformat=sample_rates=44100:channel_layouts=mono,afade=t=in:d=0.04,afade=t=out:st={d-0.08:.3f}:d=0.08,apad=pad_dur={gap}[a{i}]")
    tl.append(round(t,2)); t+=d+gap
fc.append(''.join(f'[a{i}]' for i in range(len(S)))+f"concat=n={len(S)}:v=0:a=1,highpass=f=80,afftdn=nf=-30[o]")
subprocess.run(['ffmpeg','-v','error','-y','-i',A,'-i',B,'-filter_complex',';'.join(fc),'-map','[o]','-ar','44100','/tmp/Braw.wav'],check=True)
# padankan kelantangan setiap fail sumber dahulu: ukur LUFS bahagian A dan B
def lufs(f,a=None,b=None):
    cmd=['ffmpeg','-v','info']+(['-ss',str(a),'-to',str(b)] if a is not None else [])+['-i',f,'-af','ebur128','-f','null','-']
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(cmd,capture_output=True,text=True).stderr)[-1])
split=tl[8]-0.3
la,lb=lufs('/tmp/Braw.wav',0,split),lufs('/tmp/Braw.wav',split,t)
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/Braw.wav','-af',
  f"volume='if(lt(t,{split}),{10**((-16-la)/20):.4f},{10**((-16-lb)/20):.4f})':eval=frame,alimiter=limit=0.89:level=disabled",'-ac','2','vo/vo_B_full.wav'],check=True)
print(json.dumps({'mula':tl,'akhir':round(t,2),'lufsA':la,'lufsB':lb,'A_lepas':lufs('vo/vo_B_full.wav',0,split),'B_lepas':lufs('vo/vo_B_full.wav',split,t)}))
