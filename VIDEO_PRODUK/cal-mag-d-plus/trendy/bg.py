"""python3 bg.py rakaman.mp4 out.mp4 klip.json — latar Gaya F, zoom tolak masuk per klip.
klip.json: [[mula_sumber, tempoh_output, crop_y, zoom_akhir, laju], ...]; laju < 1 = perlahan.
crop_y negatif = tambah ruang dinding di atas (cermin dinding kayu) supaya produk turun ke bawah teks."""
import subprocess,sys,json
V,O=sys.argv[1:3]; C=json.load(open(sys.argv[3]))
ins=[];fc=[]
for i,(s,d,y,z,sp) in enumerate(C):
    ins+=['-ss',str(s),'-t',str(d*sp+0.1),'-i',V]
    if y<0:
        n=-y
        fc.append(f"[{i}:v]crop=1080:{1920-n}:0:0,split[a{i}][b{i}];[b{i}]crop=1080:{n}:0:0,vflip[m{i}];[m{i}][a{i}]vstack[p{i}]")
    else: fc.append(f"[{i}:v]crop=1080:1920:0:{y}[p{i}]")
    fc.append(f"[p{i}]setsar=1,setpts=(PTS-STARTPTS)/{sp},fps=30,tpad=stop_mode=clone:stop_duration=0.3,trim=duration={d},setpts=PTS-STARTPTS,"
              f"scale=w='trunc(1080*(1+{z-1}*t/{d})/2)*2':h=-2:eval=frame,crop=1080:1920:(iw-1080)/2:(ih-1920)/2[c{i}]")
fc.append(''.join(f'[c{i}]' for i in range(len(C)))+f"concat=n={len(C)}:v=1:a=0[o]")
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fc),'-map','[o]','-c:v','libx264','-crf','16','-preset','veryfast',O],check=True)
