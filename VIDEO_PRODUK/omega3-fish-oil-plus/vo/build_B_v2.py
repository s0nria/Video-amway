"""Suara video B rakaman penuh kedua (vo_B_v2_asal.mp3). Segmen dikesan pada -40 dB; jeda dalam bahagian = 0.35 s,
antara bahagian = 0.7 s; senyap sebenar di jeda (tiada hingar latar); highpass + afftdn; -16 LUFS.
Bahagian ikut skrip: hook, masalah, EPA&DHA, kandungan, rutin, CTA. Cetak masa mula setiap bahagian."""
import subprocess,re,json
src='vo/vo_B_v2_asal.mp3'
P=[('hook',[(1.59,4.15)]),('masalah',[(4.97,7.13),(7.81,11.02)]),('epa',[(11.88,15.00)]),
   ('kandungan',[(15.63,16.75),(17.11,18.25),(18.89,19.95),(20.31,22.90)]),('rutin',[(23.69,24.96),(25.40,27.43),(27.94,29.35)]),
   ('cta',[(30.88,33.52),(34.23,36.00),(36.42,37.27)])]
fc=[];n=0;t=0.0;mula={}
for bi,(nama,segs) in enumerate(P):
    mula[nama]=round(t,2)
    for si,(s0,e0) in enumerate(segs):
        s=s0-0.08;e=e0+0.18;d=e-s
        gap=0.35 if si<len(segs)-1 else (0.7 if bi<len(P)-1 else 0.6)
        fc.append(f"[0:a]atrim={s:.3f}:{e:.3f},asetpts=PTS-STARTPTS,highpass=f=80,afftdn=nf=-28:tn=1,afade=t=in:d=0.03,afade=t=out:st={d-0.1:.3f}:d=0.1,apad=pad_dur={gap}[a{n}]")
        n+=1;t+=d+gap
fc.append(''.join(f'[a{i}]' for i in range(n))+f"concat=n={n}:v=0:a=1[o]")
subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-filter_complex',';'.join(fc),'-map','[o]','-ar','44100','-ac','1','/tmp/Bv2raw.wav'],check=True)
L=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-v','info','-i','/tmp/Bv2raw.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/Bv2raw.wav','-af',f'volume={-16-L:.2f}dB,alimiter=limit=0.89:level=disabled','-ac','2','vo/vo_B_v2.wav'],check=True)
print(json.dumps({'mula':mula,'tempoh':round(t,2)}))
