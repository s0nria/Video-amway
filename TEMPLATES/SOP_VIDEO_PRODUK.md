# SOP Video Produk Momyizz: Gaya F "Motion UGC Produk"

Ditetapkan oleh Momyizz pada 15 Dis 2026, selepas video 1 Omega-3 (`VIDEO_PRODUK/omega3-fish-oil-plus/trendy/`) diluluskan.
Gaya F ialah gabungan Gaya C (perpustakaan kesan) dan Gaya D (demo produk), di atas rakaman tangan memegang produk (UGC).

## 1. Struktur video (15–20 s, 1080×1920)
| Babak | Masa | Isi |
|---|---|---|
| Cover | 0–0.2 s | Bingkai produk + hook besar (teks) |
| Hook | 0.2–3 s | Soalan / masalah masyarakat Malaysia, teks zoom masuk, garis putih dilukis |
| Masalah | ~3–6.5 s | 2–3 cip masalah dengan ikon comel, masuk satu demi satu |
| Sumber | ~6.5–9.5 s | Sumber ramuan utama, anak panah putih ke label/gambar pada botol |
| Kandungan & khasiat | ~9.5–13.5 s | Overlay ramuan + dos + khasiat rasmi (ikon), garis bulat bergerak pada produk |
| Kenapa penting | ~13.5–16.5 s | Peranan ramuan dalam badan / fakta KKM + cara ambil |
| CTA | ~16.5–20 s | "Klik LINK di Bio" + **satu sticker sahaja** + penafian |

## 2. Peraturan reka bentuk (wajib)
- Trendy, kemas, menarik: motion grafik UGC, zoom produk (tolak masuk 1.06–1.10) dan zoom teks, flash putih di setiap potongan, bingkai garis putih bergerak, garis/anak panah dilukis, ikon emoji/3D comel yang beranimasi.
- Teks & ikon **tidak menutup produk atau tulisan pada label**. Letak di jalur atas (y 230–650) atau ruang dinding kosong; semak setiap babak pada still.
- **Satu sticker sahaja**, di babak CTA.
- Overlay untuk tonjolkan: sumber ramuan, kandungan/dos, khasiat, kepentingan ramuan dalam badan.
- Palet `AMWAY_BRAND/BRAND.md`; tanda nama `@empayarbiz_momyizz`; tiada lagu dalam fail (tambah dalam app).
- Reka bentuk ikut sasaran:
  | Sasaran | Nada & visual |
  |---|---|
  | Umum | Sage/krim, ikon neutral |
  | Wanita | Lebih lembut (kayu, pic, bunga), tulisan tangan Caveat lebih banyak |
  | Kanak-kanak / ibu bapa | Warna ceria, ikon kartun bulat, ayat ringkas untuk mak ayah (bukan dakwaan untuk kanak-kanak kecuali di label rasmi) |
  | Warga emas / keluarga | Teks lebih besar, kontras tinggi, tempo lebih perlahan |

## 3. Skrip (wajib)
1. **Jangan berulang**: sebelum tulis, semak skrip produk yang sama dalam `VIDEO_PRODUK/<produk>/data.json` dan skrip lain dalam repo; tukar sudut hook, masalah dan contoh.
2. Hook & masalah dari **masalah masyarakat Malaysia** (contoh: kolesterol, darah tinggi, kencing manis, obesiti, makan luar, kerja syif, mak-mak sibuk). Data boleh dipetik dari KKM / NHMS dengan sumber kecil di skrin.
3. Penyelesaian: terangkan **bagaimana ramuan membantu**, tetapi dakwaan **produk** hanya ikut halaman rasmi amway.my / `AMWAY_BRAND/KEY_SELLING.md`.
   - Fakta umum ramuan (contoh: "omega-3 dari ikan bantu kekalkan tahap trigliserida") boleh guna **jika** ada sumber rasmi (KKM/WHO/AHA/NIH), dan dibentangkan sebagai info pemakanan umum, bukan dakwaan produk.
   - Jangan kata produk merawat/menurunkan penyakit (kolesterol, darah tinggi dll.). Guna "sokong", "bantu kekalkan" mengikut sumber.
4. Nama produk tidak disebut dalam teks post awam (ikut peraturan sedia ada). Penafian: "Perkongsian ilmu umum. Bukan nasihat perubatan."

## 4. Aset AI (video AI, ikon 3D)
Bila rakaman tidak cukup (contoh: ikan berenang, organ badan, ikon 3D), Claude sediakan **prompt siap salin** (butang salin) untuk ChatGPT (gambar/ikon 3D, PNG latar telus) atau Google Flow (klip video 9:16). Momyizz jana, muat turun, dan muat naik/kongsi link Drive; Claude masukkan ke dalam video.
- Prompt ikon 3D: gaya clay/3D comel, palet sage-krim-kayu, latar telus, satu objek, tiada teks/logo.
- Prompt video AI: 9:16, 4–6 s, kamera perlahan, tiada teks, tiada produk/logo jenama (produk sebenar datang dari rakaman).

## 5. Langkah kerja
1. Muat turun rakaman (Drive: `drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t`), buat contact sheet, petakan babak & kedudukan produk.
2. Kumpul fakta rasmi (amway.my) + data KKM jika perlu; simpan dalam `VIDEO_PRODUK/<produk>/README.md`.
3. Tulis skrip (bahagian 3), pilih sasaran (bahagian 2), sediakan prompt AI jika perlu (bahagian 4).
4. Bina `bg.py` (klip + zoom) dan `v*.html` (animasi, `window.seek`), render dengan `render.js`, gabung dengan ffmpeg (rujuk `VIDEO_PRODUK/omega3-fish-oil-plus/trendy/README.md`).
5. QC pada still setiap babak: produk/label tidak ditutup, safe zone, satu sticker, ejaan, fakta.
6. Hantar ke `/mnt/project-files/<produk>/`, commit skrip pembina.

## 6. Suntingan voiceover (arahan Momyizz, 20–21 Dis 2026)
1. Beri skrip penuh satu video dalam satu blok kod dengan tanda `[jeda]` antara bahagian (ikut susunan kad); Momyizz rekod sekali gus dalam satu fail.
2. **Buang sebutan berulang, kekalkan bacaan yang terakhir.** Claude tak dapat dengar audio: petakan segmen (silencedetect -40 dB) kepada ayat skrip ikut tempoh; jika ada segmen yang nampak berulang atau tak pasti, nyatakan kepada Momyizz.
3. **Kelajuan 1.2x** (atempo=1.2) dan **buang buffer senyap**: jeda 0.1 s dalam satu bahagian, 0.25 s antara bahagian.
4. Suara jelas & kuat selaras: EQ (potong 200 Hz -2 dB, naik 3.5 kHz +3 dB) + kompresor ringan, kemudian -14 LUFS (ukur ebur128, gain tetap + limiter; jangan loudnorm dinamik kerana ia menguatkan hingar).
5. Bersihkan bunyi bising & latar suara: highpass 80 Hz + afftdn, jeda diganti senyap sebenar, fade 30–100 ms di setiap potongan (tiada klik), buang bunyi pendek bukan suara.
6. **Hantar audio yang dah diedit (MP3) untuk Momyizz dengar dahulu**, baru masukkan ke video.
7. Jangan campur rakaman skrip lain ke dalam video (contoh: hook video C dalam video B).
Contoh pembina: `VIDEO_PRODUK/omega3-fish-oil-plus/vo/build_B_v2.py`.
