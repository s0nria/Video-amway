# 10 video Omega-3 Fish Oil Plus (15 Dis 2026)

Fakta dari amway.my (semak 15 Dis 2026): https://www.amway.my/pdpcontent/MYBN/126132_en.html
- 286 mg EPA + 214 mg DHA = 500 mg omega-3 sebiji; EPA & DHA sokong kesihatan otak & jantung
- 15 IU vitamin E (tokoferol campuran) untuk sokongan antioksidan
- Ikan kecil (bilis, sardin, makarel) dari perairan Peru, arus Humboldt
- Tiada pewarna, perisa, pengawet tiruan; kurang rasa hanyir (halaman 126136); ramuan ada minyak limau nipis
- Dewasa 1 softgel sekali sehari selepas makan; hamil/menyusu rujuk doktor; gelatin lembu
- TIADA dakwaan sendi / antiradang / kulit di halaman rasmi

Struktur 17.5 s: cover 0–0.2 s, hook 0.2–3, masalah 3–8, penyelesaian 8–14, CTA 14–17.5, penafian 11–17.5, tanda nama sepanjang video.

Render (perlu font VIDEO_3D/fonts, sticker AMWAY_BRAND/STICKERS):
```bash
node layers.js            # lapisan PNG ke L/<id>/
python3 compose.py all [rakaman.mp4]   # MP4 ke out/
```
Rakaman asal: 640x1280, bahagian ungu bermula ~51 s, jadi clip mula ≤ 41 s.
`fish.html` + `comp3.py`: ilustrasi ikan yang ganti limau nipis dalam poster 108494.

## 3 video review guna rakaman utama Drive (15 Dis 2026)
Rakaman utama: Google Drive id `1k2JDDb9lR0WPy_OubhslPkKpWplQ2Z1e` (82 s, 1080x2520 potret selepas putaran).
Muat turun: `curl -L -o main.mp4 "https://drive.usercontent.google.com/download?id=1k2JDDb9lR0WPy_OubhslPkKpWplQ2Z1e&export=download&confirm=t"`
Peta rakaman: 0–18 s botol (6–10 s close-up label), 22–28 s label belakang, 30–33 s dinding kosong (elak), 34–41 buka botol, 42–56 tuang softgel, 58–70 botol + penutup berisi softgel, 70–80 close-up.
Klip dalam `review3.json` ([mula, tempoh, crop_y]); render: `python3 compose_review.py main.mp4 [id]` → `out_review/`.
A = tanpa VO (01), B = VO skrip 02, C = VO skrip 05. Audio kosong; VO pengguna dimasukkan kemudian.
VO pengguna (`omega 3.mp3`, 63 s): bahagian 0–31.8 s = skrip 02 (video B), 31.8–63.2 s = skrip 05 (video C). Jeda dipendekkan ke 0.2 s + loudnorm (`vo/vo_B.wav`, `vo/vo_C.wav`), suara mula 0.3 s. B = 27 s, C = 27.7 s; babak dalam `times`.
