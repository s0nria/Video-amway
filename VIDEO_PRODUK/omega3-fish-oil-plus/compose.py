import json,subprocess,sys
V=sys.argv[2] if len(sys.argv)>2 else '/mnt/user-data/uploads/a28523d7-e965d8554679ec93c9118fec869f553b.mp4'
P='/mnt/user-data/uploads/6ca6536c-IMG_20261215_073159_1.jpg'
T=17.5
LAY=[('hook',0.2,3.0),('prob',3.0,8.0),('sol1',8.0,11.0),('sol2',11.0,14.0),('cta',14.0,T),('disc',11.0,T),('wm',0,T),('cover',0,0.2)]
def bg(src,start,dur,idx,lab):
    if src=='p':
        return f"[{idx}:v]crop=1080:1920:0:360,scale=w='trunc(1080*(1+0.07*t/{dur})/2)*2':h=-2:eval=frame,crop=1080:1920,setsar=1,fps=30,trim=duration={dur},setpts=PTS-STARTPTS[{lab}]"
    return f"[0:v]trim=start={start}:duration={dur},setpts=PTS-STARTPTS,scale=1080:2160,crop=1080:1920:0:120,setsar=1,fps=30[{lab}]"
only=sys.argv[1] if len(sys.argv)>1 and sys.argv[1]!='all' else None
for v in json.load(open('data.json')):
    if only and v['id']!=only: continue
    ins=['-i',V,'-loop','1','-t',str(T),'-i',P]
    fc=[bg(v['clip1'][1],v['clip1'][0],8.0,1,'b1'),bg(v['clip2'][1],v['clip2'][0],T-8.0,1,'b2'),"[b1][b2]concat=n=2:v=1:a=0[bg]"]
    last='bg'
    for i,(k,st,en) in enumerate(LAY):
        n=i+2
        ins+=['-loop','1','-t',str(T),'-i',f"L/{v['id']}/{k}.png"]
        if k in('wm','cover'):
            fc.append(f"[{n}:v]format=rgba[l{i}]"); y='0'
        else:
            fc.append(f"[{n}:v]format=rgba,fade=t=in:st={st}:d=0.3:alpha=1[l{i}]")
            y=f"'if(lt(t,{st}+0.35),50*(1-(t-{st})/0.35),0)'"
        fc.append(f"[{last}][l{i}]overlay=x=0:y={y}:enable='between(t,{st},{en})'[o{i}]"); last=f"o{i}"
    fc.append(f"[{last}]format=yuv420p[out]")
    ins+=['-f','lavfi','-t',str(T),'-i','anullsrc=r=44100:cl=stereo']
    na=len(LAY)+2
    cmd=['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fc),'-map','[out]','-map',f'{na}:a','-t',str(T),'-r','30','-c:v','libx264','-preset','medium','-crf','20','-c:a','aac','-b:a','128k','-movflags','+faststart',f"out/{v['id']}.mp4"]
    subprocess.run(cmd,check=True); print('done',v['id'])
