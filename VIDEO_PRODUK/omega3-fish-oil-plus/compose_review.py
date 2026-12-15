"""3 video review guna rakaman utama Drive (1080x2520 potret selepas putaran).
python3 compose_review.py <rakaman.mp4> [id]   -> out_review/*.mp4
Klip: [mula_saat, tempoh, crop_y]; jumlah tempoh klip = T - 0.2 s. Pilihan per video: T, times (babak), vo (fail suara)."""
import json,subprocess,sys,os
V=sys.argv[1]; only=sys.argv[2] if len(sys.argv)>2 else None
T=17.5
LAY=[('hook',0.2,3.0),('prob',3.0,8.0),('sol1',8.0,11.0),('sol2',11.0,14.0),('cta',14.0,T),('disc',11.0,T),('wm',0,T),('cover',0,0.2)]
data={d['id']:d for d in json.load(open('data.json'))}
os.makedirs('out_review',exist_ok=True); os.makedirs('bg',exist_ok=True)
for r in json.load(open('review3.json')):
    if only and r['id']!=only: continue
    T=r.get('T',17.5); tm=r.get('times',{})
    LAY=[(k,*tm.get(k,d)) for k,*d in [('hook',0.2,3.0),('prob',3.0,8.0),('sol1',8.0,11.0),('sol2',11.0,14.0),('cta',14.0,T)]]
    LAY+=[('disc',LAY[3][1],T),('wm',0,T),('cover',0,0.2)]
    ct,cy=r['cover']
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ct),'-i',V,'-frames:v','1','-vf',f'crop=1080:1920:0:{cy}','-q:v','2',f"bg/{r['id']}_cover.jpg"],check=True)
    subprocess.run(['node','layers.js',r['id']],check=True)
    ins=[];fc=[];labs=[]
    # tempoh dikira dari t=0.2 (cover di atas); klip pertama tambah 0.2 s
    for i,(s,d,y) in enumerate(r['clips']):
        if i==0: d+=0.2
        ins+=['-ss',str(s),'-t',str(d),'-i',V]
        fc.append(f"[{i}:v]crop=1080:1920:0:{y},setsar=1,fps=30,trim=duration={d},setpts=PTS-STARTPTS,"
                  f"scale=w='trunc(1080*(1+0.05*t/{d})/2)*2':h=-2:eval=frame,crop=1080:1920[c{i}]")
        labs.append(f"[c{i}]")
    n0=len(r['clips'])
    fc.append(''.join(labs)+f"concat=n={n0}:v=1:a=0[bg]")
    last='bg'
    for i,(k,st,en) in enumerate(LAY):
        n=n0+i
        ins+=['-loop','1','-t',str(T),'-i',f"L/{r['id']}/{k}.png"]
        if k in('wm','cover'):
            fc.append(f"[{n}:v]format=rgba[l{i}]"); y='0'
        else:
            fc.append(f"[{n}:v]format=rgba,fade=t=in:st={st}:d=0.3:alpha=1[l{i}]")
            y=f"'if(lt(t,{st}+0.35),50*(1-(t-{st})/0.35),0)'"
        fc.append(f"[{last}][l{i}]overlay=x=0:y={y}:enable='between(t,{st},{en})'[o{i}]"); last=f"o{i}"
    fc.append(f"[{last}]format=yuv420p[out]")
    na=n0+len(LAY)
    if r.get('vo'):  # suara mula 0.3 s (selepas cover)
        ins+=['-i',r['vo']]; fc.append(f"[{na}:a]adelay=300|300,apad,atrim=0:{T},afade=t=out:st={T-0.4}:d=0.4[aud]"); amap='[aud]'
    else:
        ins+=['-f','lavfi','-t',str(T),'-i','anullsrc=r=44100:cl=stereo']; amap=f'{na}:a'
    subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fc),'-map','[out]','-map',amap,'-t',str(T),'-r','30',
        '-c:v','libx264','-preset','medium','-crf','20','-c:a','aac','-b:a','128k','-movflags','+faststart',f"out_review/{r['out']}.mp4"],check=True)
    print('done',r['out'])
