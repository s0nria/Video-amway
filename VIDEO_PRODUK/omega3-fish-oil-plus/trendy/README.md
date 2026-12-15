# Video 1 gaya trendy (15 Dis 2026)
Gaya tetap Momyizz: motion grafik UGC, zoom produk/teks, garis putih bergerak, flash di potongan, ikon emoji comel,
overlay sumber/kandungan/khasiat/kepentingan, teks & ikon tidak menutup produk atau tulisan pada label,
SATU sticker sahaja di babak CTA.
```bash
python3 bg.py main.mp4 /tmp/v1bg.mp4          # rakaman latar 20 s (klip + zoom)
node render.js v1.html /tmp/v1f 30            # lapisan grafik telus, 600 bingkai
ffmpeg -i /tmp/v1bg.mp4 -framerate 30 -i /tmp/v1f/%04d.png -f lavfi -t 20 -i anullsrc=r=44100:cl=stereo \
  -filter_complex "[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v]" -map "[v]" -map 2:a -t 20 \
  -c:v libx264 -crf 19 -c:a aac ../out_review/video1-trendy-jarang-makan-ikan.mp4
```
Babak: cover 0–0.2, hook 0.2–3, masalah 3–6.5, sumber 6.5–9.5, kandungan 9.5–13.5, kenapa penting 13.5–16.5, CTA 16.5–20.
