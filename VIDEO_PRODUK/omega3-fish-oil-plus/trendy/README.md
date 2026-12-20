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

## Video 02 "Sebiji omega-3 pergi mana?" (khasiat ramuan dalam badan)
`python3 bg.py main.mp4 /tmp/v2bg.mp4 v2_klip.json` → `node render.js v2.html /tmp/v2f 30` → ffmpeg overlay (sama seperti video 1) → `../out_review/video2-trendy-khasiat-dalam-badan.mp4`.
Babak: hook 0.2–3, fakta Malaysia 3–6.5, peta badan 6.5–11 (klip dinding kosong 29.5 s, laju 0.78), vitamin E 11–14, semua dalam sebiji 14–16.5, CTA 16.5–20.
Sumber fakta: DOSM Statistik Sebab Kematian 2025 (data 2024: penyakit jantung iskemik no. 1, 13.0%); NIH ODS fakta omega-3 (dinding sel, DHA di otak & retina, penukaran ALA sedikit) & vitamin E (antioksidan, lindungi sel daripada radikal bebas); amway.my (dos, otak & jantung).

## Video B semula (Gaya F + suara Momyizz, 27 s)
`python3 bg.py main.mp4 /tmp/vBbg.mp4 vB_klip.json` → `node render.js vB.html /tmp/vBf 30` → ffmpeg overlay + `../vo/vo_B.wav` (adelay 300 ms) → `../out_review/videoB-trendy-VO-otak-jantung.mp4`.
Babak ikut jeda suara: hook 0.2–3.3 (ECG garis putih), masalah 3.3–8.7 (bateri susut), EPA&DHA otak & jantung 8.7–12.5, kaunter 286/214 mg 12.5–18.2, rutin 18.2–22.5, CTA 22.5–27.

## Video C semula (Gaya F + suara Momyizz, 31 s; hook "baca label dulu" dari sumber 27.4–29.9 s, babak dipeta dengan MAP dalam vC.html)
`python3 bg.py main.mp4 /tmp/vCbg.mp4 vC_klip.json` → `node render.js vC.html /tmp/vCf 30` → ffmpeg overlay + `../vo/vo_C.wav` → `../out_review/videoC-trendy-VO-baca-label.mp4`.
Babak: hook STOP + kanta 🔍 0.2–3, silap biasa (coretan merah) 3–10.5, label EPA/DHA bertanda ✓ 10.5–17, cop 500 mg 17–23, CTA 23–27.7.
Video A (tanpa VO) versi Gaya F = video 1 (`v1.html`).

## Video B + VO tambahan (33.6 s, 20 Dis)
Suara (diluluskan 21 Dis): `python3 vo/build_B_v2.py` → `vo/vo_B_v2.wav` (25 s, 1.2x). Video 26.3 s; babak dipeta dengan MAP dalam vB.html: masalah 2.75, EPASuara penuh: `python3 vo/build_B.py` → `vo/vo_B_full.wav` (skrip 02 hingga 23.0 s; ayat 25.6 s ke atas milik video C; VO tambahan bacaan penuh 0.9–18.2 s, bahagian perlahan 7.4–10.8 s dibuang; -16 LUFS). Video 38 s: kaunter 12.5–22.4, Rutin mudah 22.4–33.3, CTA 33.3–38.DHA 7.8, kaunter 10.75, Rutin mudah 16.7, CTA 22.45.
