# Video Cranberry Probiotic (Gaya F, sasaran wanita)

## Video 1 "Probiotik khas untuk wanita" (15 s, 21 Dis 2026)
Rakaman Momyizz (Drive, 4 fail, 1080x2520 potret): v1 = 1iZ-uO_fd70ZgxmFGksy7AmVyxf1EjbT4 (kotak depan/belakang/sisi), v2 = 1Bhno9vGfy413qZAF1XPrY9cKJ2P5rrmL (kotak + pek atas meja), v3 = 1zLZ5KdNx_FIZNP5c2VaoX-1UHKFF3tu8 (pek disusun atas kotak), v4 = 1V6lPLi9pKdPznM9rqtHRU2JwrhVuZlce (koyak pek, serbuk di tapak tangan).
Muat turun: `curl -L -o /tmp/cvid/raw/vN.mp4 "https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t"`.
```bash
python3 bg.py - /tmp/cvid/bg.mp4 klip.json      # klip.json: [fail, mula, tempoh, crop_y, zoom]
node render.js v1.html /tmp/cvid/f 30
ffmpeg -i /tmp/cvid/bg.mp4 -framerate 30 -i /tmp/cvid/f/%04d.png -f lavfi -t 15 -i anullsrc=r=44100:cl=stereo \
  -filter_complex "[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v]" -map "[v]" -map 2:a -t 15 -c:v libx264 -crf 19 out.mp4
```
Babak: hook "Probiotik khas untuk wanita, 12 tahun ke atas" 0–3, label kotak "10 billion CFUs/2g" (bulatan + anak panah) 3–6, kandungan (3 strain dikaji klinikal, inulin + FOS, 150mg kranberi) 6–9.5, khasiat rasmi pH optimum / mikrobiota faraj / usus + cara ambil + tak perlu peti sejuk 9.5–12, CTA + sticker tanda hati 12–15.
Fakta: amway.my 125341 + label kotak (10 bilion CFU tertera pada sisi kotak: La-14 2.23, HN001 2.42, NCFM 5.35 x10^9 CFU/2g).
