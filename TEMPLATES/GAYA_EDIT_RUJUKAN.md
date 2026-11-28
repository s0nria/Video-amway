# Gaya Edit Rujukan (talking-head + grafik timbul)

Dianalisa dari reel Threads rujukan (44 saat, 9:16, 720×1280, 30fps).
Fail video asal **tidak** disimpan dalam repo (kandungan orang lain).
Rujukan kedua ada di bahagian **Gaya B** di bawah.

# Gaya A — Tutorial bertenaga (grafik banyak)

## Struktur
| Masa | Babak |
|---|---|
| 0–2s | **Hook**: tajuk besar "5 STEP / EDIT VIDEO / di Claude" + kad pratonton "sebelum/selepas" di tangan |
| 2–36s | 5 step, setiap step = 1 tajuk kekal (`STEP 1 · …`) + 1–3 sisipan grafik |
| 36–44s | **CTA**: kotak "Comment EDIT", ikon like / share / save / follow muncul satu-satu, @handle |

Tempo: potongan / sisipan grafik setiap **2–5 saat** (11 potongan babak dalam 44s). Tiada jeda senyap.

## Lapisan visual
1. **Video A-roll**: cakap ke kamera, separuh badan, cahaya semula jadi, latar kemas (langsir + meja).
2. **Tajuk step** (atas, ~15% dari atas): label kecil putih `STEP 3`, di bawahnya tajuk **huruf besar, kuning, tebal, bayang lembut**, 1–2 baris.
3. **Sari kata** (tengah, ~60% dari atas): 2–3 perkataan sahaja, putih tebal, satu perkataan kunci diwarnakan **kuning** (cth. "edit **video** dalam", "copy **link** tu").
4. **Kad info** (atas): kad krim bucu bulat, tajuk biru, ikon + label kecil (cth. "3 TOOLS JE": FFmpeg / HyperFrames / yt-dlp). Item muncul berturutan, tanda ✓ hijau bila disebut.
5. **Sticker gelembung** (kanan atas, condong sedikit): latar kuning, teks biru tebal huruf besar ("COPY LINK, PASTE DEKAT CLAUDE").
6. **Skrin penuh (screen recording)**: A-roll diganti terus dengan rakaman skrin, sari kata kekal di tengah.
7. **Kotak taip** (bawah): kotak krim yang menaip prompt huruf demi huruf (kesan typewriter).
8. **Imej bertaburan**: thumbnail fail/footage "terbang" masuk dan tersusun di atas kepala (montaj).

## Warna & tipografi (rujukan)
- Kuning tajuk ~ `#F5D63D`, biru teks ~ `#2F5BEA`, krim kad ~ `#FFF8DC`, putih sari kata + bayang hitam lembut.
- Font: sans-serif tebal geometri (ala Montserrat / Inter Black) untuk tajuk; sans biasa tebal untuk sari kata.
- **Untuk Momyizz**: kekalkan susun atur & rentak, tetapi tukar warna kepada palet dalam `AMWAY_BRAND/BRAND.md` (jangan salin warna rujukan bulat-bulat).

## Gerakan
- Tajuk: pop-in (skala 0.8→1, ~6 bingkai), kekal sepanjang step.
- Kad & sticker: slide/pop dari atas, item dalam kad stagger ~0.3s.
- Sari kata: tukar setiap frasa, tiada animasi panjang.
- Peralihan ke skrin penuh: potong terus (hard cut), bukan fade.

# Gaya B — Cerita santai (minimal, sari kata watak utama)

Rujukan: reel 95 saat, 9:16, cakap ke kamera di tepi tingkap (cahaya semula jadi), mic klip kecil.
Isi asal ialah bisnes lain (bukan Amway). **Hanya teknik editing yang diambil**: jangan salin warna, CTA, logo atau isinya.

## Struktur
| Masa | Babak |
|---|---|
| 0–3s | **Hook kad tajuk** di bawah tengah: label kecil berpisah titik (`A · B · C`), tajuk 2 baris huruf besar, sub-tajuk tulisan tangan |
| 3–88s | Cerita satu nafas: A-roll panjang, diselang **B-roll pendek 2–4s** (lokasi, acara, tangkap layar app) |
| 88–95s | **Kad CTA**: latar A-roll dikaburkan, soalan besar 2 baris, baris tulisan tangan, butang pil "Komen …", anak panah lakaran, @handle |

Tempo: jauh lebih perlahan dari Gaya A. Hanya ~4 potongan babak keras; selebihnya rentak datang dari sari kata.

## Teknik utama
- **Sari kata di atas kepala** (~8–10% dari atas, bukan tengah), 1–2 baris, putih nipis-sederhana, tanpa kotak.
- **Satu perkataan kunci membesar**: perkataan penting jadi huruf besar, tebal, warna aksen, ~2× saiz (cth. "tak ada **CREDIT**", "bahagian **REWARDS** you"). Perkataan lain kekal kecil.
- **Fon campur**: sans tebal untuk tajuk + fon **tulisan tangan** untuk sub-tajuk/nota (beri rasa personal).
- **Ikon + angka kecil** timbul di sisi badan (cth. ikon hadiah + "50,000 POINT") — callout ringkas, bukan kad penuh.
- **Tangkap layar app** sebagai kad bucu bulat di tengah, dengan **bulatan lakaran** mengelilingi angka penting.
- **B-roll potong terus**, sari kata kekal berjalan di atasnya.
- Penutup: **blur latar + kad teks** (bukan skrin warna rata).

## Bila guna yang mana (Momyizz)
- **Gaya A**: tutorial / "X step" / cara guna produk / perbandingan.
- **Gaya B**: storytelling, testimoni, personal branding, soft-sell.
- Warna aksen dan fon: ikut `AMWAY_BRAND/BRAND.md`.

## Alat (dalam sesi Claude Code)
- `ffmpeg` — potong, gabung, campur audio, bingkai kontak (`fps=1,tile=9x5`).
- `hyperframes` (npm, HTML → MP4) — tajuk, sari kata, kad, sticker.
- `yt-dlp` — muat turun rujukan (YouTube/IG/TikTok). Threads tak disokong; guna halaman embed:
  `curl -sL "https://www.threads.com/@USER/post/ID/embed"` → ambil `<source src=…>` → `curl` fail MP4.
