---
name: edit-video
description: Edit video Amway Momyizz (raw footage talking-head → reel 9:16 siap) guna FFmpeg, HyperFrames dan yt-dlp, ikut Gaya A (tutorial, grafik banyak), Gaya B (cerita santai, kata kunci membesar) Gaya C (pameran 18 kesan: scene text, cover story, paper cut, before/after, orbit…) Gaya D (demo produk sinematik: panel spek atas, bulatan makro, sari kata satu perkataan) atau Gaya E (vlog: recap montaj ikut beat, day in my life) dalam TEMPLATES/GAYA_EDIT_RUJUKAN.md. Guna bila pengguna muat naik video (MOV/MP4) untuk diedit, minta sari kata/hook/grafik/CTA, minta muat turun atau analisa video rujukan (Threads/IG/TikTok/YouTube), atau sebut "edit video", "gaya A", "gaya B", "gaya C", "gaya D", "gaya E", "vlog", "recap", "day in my life", "demo produk", "effect".
---

# Edit Video Momyizz

Ikut penjaga repo dalam `CLAUDE.md` dahulu: Amway sahaja.

## 1. Pastikan alat ada (sesi cloud bermula kosong)
```bash
command -v ffmpeg  || (apt-get update -qq && apt-get install -y -qq ffmpeg)
command -v yt-dlp  || pip install -q -U yt-dlp
command -v hyperframes || npm install -g hyperframes
```
Bantuan HyperFrames: `hyperframes --help` (`init`, `preview`, `render`, `check`, `snapshot`).

## 2. Baca rujukan
Dalam repo Video-amway guna laluan repo. Di luar repo (skill dimuat naik ke akaun Claude), fail yang sama ada dalam folder `references/` di sebelah SKILL.md ini.
| Repo Video-amway | Skill dimuat naik |
|---|---|
| `TEMPLATES/GAYA_EDIT_RUJUKAN.md`: Gaya A, B, C, D, E (struktur, lapisan, gerakan, perpustakaan 18 kesan, demo produk) | `references/GAYA_EDIT_RUJUKAN.md` |
| `AMWAY_BRAND/BRAND.md`: palet, font (Fredoka / Nunito / Caveat), sticker, CTA | `references/BRAND.md` |
| `PRODUCTION_STANDARD.md`: safe zone, saiz teks, audio, eksport, QC | `references/PRODUCTION_STANDARD.md` |
| `AMWAY_BRAND/KEY_SELLING.md`: kalau ada produk | `references/KEY_SELLING.md` |
| `TEMPLATES/PROMPT_EDIT.md`: prompt siap guna ikut jenis video, pek gaya, ayat tambahan, semakan | `references/PROMPT_EDIT.md` |
| `TEMPLATES/PROMPT_BANK_ASAL.md`: salinan penuh prompt bank asal (rujukan tambahan; peraturan Amway tetap mengatasi) | `references/PROMPT_BANK_ASAL.md` |

Pilih gaya: **A** untuk tutorial / "X step" / cara guna; **B** untuk storytelling / testimoni / soft-sell; **C** = kesan pilihan (boleh dicampur ke A/B); **E** = vlog (E1 recap ikut beat: `hyperframes beats`; E2 day in my life); **D** = demo produk fizikal (gambar produk mesti foto sendiri, latar dibuang dengan rembg). Tak pasti → tanya pengguna.
Kesan yang perlu segmentasi orang (scene text, paper cut, blackout, green screen, orbit): `pip install rembg` atau MediaPipe untuk mask per bingkai.

## 2b. Guna prompt bank
Padankan video dengan prompt dalam `PROMPT_EDIT.md` (jenis video → bahagian 2–5, `Style:` → bahagian 6, ayat tambahan → bahagian 7). Kalau pengguna beri prompt sendiri, gabungkan dengan bahagian 0 (Asas Momyizz) dan sesuaikan ikut isi video: tempoh, topik, produk, gaya. Nyatakan prompt mana yang dipakai.

## 3. Petakan gaya ke jenama (jangan guna warna rujukan)
| Unsur rujukan | Momyizz |
|---|---|
| Tajuk kuning tebal | Fredoka 700, Kayu `#A3876A` atau Sage gelap `#556A4C` |
| Sari kata putih + kata kunci berwarna | Nunito 800 putih, kata kunci Kayu / Sage |
| Kad info krim | Kertas `#FBF9F4` / Krim `#F2EEE5`, teks Dakwat `#35362F` |
| Sticker gelembung | Sage gelap + teks Kertas |
| Nota tulisan tangan | Caveat 700, maksimum 1 pada satu masa |
| Tanda nama | **@empayarbiz_momyizz** penjuru kanan atas sepanjang video (WAJIB) |

Peraturan Amway: nama produk/jenama TIDAK dalam sari kata atau teks atas skrin post awam; tiada harga RM, "percuma/free", dakwaan perubatan atau pendapatan.

## 4. Aliran kerja
1. `ffprobe` footage → tempoh, saiz, fps.
2. Transkrip ucapan (Whisper jika ada; jika tidak, minta skrip dari pengguna) → sari kata 2–3 perkataan setiap frasa.
3. FFmpeg: buang jeda senyap (`silencedetect`), potong, normalkan audio (-14 LUFS).
4. HyperFrames: bina komposisi HTML (tajuk, sari kata, kad, sticker, CTA) atas footage, `hyperframes check`, kemudian `render`.
5. QC: `ffmpeg -vf "fps=1,scale=180:-1,tile=9x5"` → semak bingkai kontak terhadap safe zone dan senarai semak `PRODUCTION_STANDARD.md`.
6. Hantar MP4 kepada pengguna. Jangan commit MP4 besar atau video orang lain.

## 5. Muat turun video rujukan
- YouTube / IG / TikTok: `yt-dlp -o "%(id)s.%(ext)s" URL` (simpan dalam scratchpad, bukan repo).
- Threads (yt-dlp tak sokong): `curl -sL "https://www.threads.com/@USER/post/ID/embed"` → ambil `<source src=…>` (tukar `&amp;` → `&`) → `curl` MP4. Post yang perlu log masuk: minta pengguna muat naik fail.
- Analisa: `select='gt(scene,0.25)'` untuk titik potong + bingkai kontak. Rujukan dari bisnes lain: ambil teknik sahaja, bukan warna/CTA/isi.
- Gaya baharu yang pengguna suka → tambah sebagai Gaya D, E… dalam `TEMPLATES/GAYA_EDIT_RUJUKAN.md` (repo Video-amway), kemudian jalankan `bash CLAUDE_PROJECT/bina_skill_edit_video.sh` dan minta pengguna muat naik semula `CLAUDE_PROJECT/edit-video.zip`.

## 6. Katalog visual
Katalog gaya (storyboard Gaya A/B/C, 20 kesan, pek gaya, pembina arahan) diterbitkan dan dipin di claude.ai: https://claude.ai/artifact/P32bwjKoH3i2oPVqsJ4Y2z. Sumber: `CLAUDE_PROJECT/katalog-gaya.html`. Bila gaya/kesan baharu ditambah, kemas kini fail ini dan terbitkan semula ke URL yang sama (Artifact publish dengan `url`).

## 7. Lagu
Cadangan lagu trending TikTok Malaysia (dikemas kini setiap Isnin): `TEMPLATES/LAGU_TRENDING.md`, halaman dipin https://claude.ai/artifact/9MnUDowChK9r1hsnwgzjx7. Cadangkan 1–2 lagu ikut gaya, tetapi MP4 dihantar tanpa lagu berhak cipta; pengguna tambah lagu dalam app semasa posting.
