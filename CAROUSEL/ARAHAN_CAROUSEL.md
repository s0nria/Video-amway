# Arahan carousel IG + TikTok (WAJIB setiap sesi)

Status: **DISAHKAN pengguna, 10 Dis 2026.** Guna untuk setiap carousel baharu dan setiap kali edit carousel.

## 1. Sentiasa sediakan dua set
| Set | Saiz | Frame selamat (ayat DAN icon) |
|---|---|---|
| Instagram + Threads | 1080 × 1350 (4:5) | x 100–920, y 165–1060 |
| TikTok photo mode | 1080 × 1440 (3:4) | x 100–920, y 165–1140 |

- **Ayat, kad, label, handle, icon 3D dan sticker muka mesti semuanya dalam frame.** Hanya latar dan hiasan (contoh alas meja) boleh keluar.
- Jangan guna 9:16 untuk carousel TikTok: gambar kena zoom dan ayat terpotong.
- Kalau tak muat, pendekkan ayat atau kecilkan icon. Jangan tolak keluar frame.
- Ayat tidak boleh bertindih dengan icon atau sticker.

## 2. Icon dan sticker
- Icon 3D clay/kawaii sebenar dengan garis putih. Kalau belum ada, beri prompt ChatGPT siap salin untuk setiap icon. Buang latar hitam sebelum guna.
- Sticker muka Momyizz **kecil di sebelah icon pada setiap slaid**, pose ikut isi slaid. Slaid akhir: sticker yang sama set, lebih besar.
- Satu set pakaian sahaja dalam satu carousel. Ambil dari `AMWAY_BRAND/STICKERS/`.

## 3. Semak sebelum hantar
1. Jalankan `render_semak.py`. Semua slaid mesti LULUS untuk IG dan TikTok.
2. Tengok sendiri semua slaid: ejaan, pertindihan, handle `@empayarbiz_momyizz`.
3. Fakta kesihatan ada sumber. Slaid akhir ada "Perkongsian ilmu umum. Bukan nasihat perubatan."

## 4. Cara hantar kepada pengguna
1. Preview semua slaid dahulu.
2. **Butang download untuk setiap gambar**, dalam galeri (artifact dengan keupayaan `downloads`), asingkan IG dan TikTok. Beri juga fail PNG satu-satu. Jangan beri zip sahaja.
3. Kapsyen IG dan kapsyen Threads (≤500 aksara), setiap satu ada butang Salin.
4. Checklist posting dengan kiraan progres: Sebelum post / Instagram / TikTok / Threads / Lepas post.
5. Nama fail: `IG-01-tajuk.png`, `TikTok-01-tajuk.png`. Versi edit tambah `-v2`, `-v3`.

## Templat
- `templat.html`: contoh "5 sarapan otak bawah 10 minit" (data slaid dalam `D`, pose sticker dalam `P`). Icon disusun automatik dalam frame.
- `render_semak.py`: render dua set dan semak frame. Tukar senarai `N` ikut nama slaid.
- Templat perlukan folder `a/` di sebelahnya (tidak disimpan dalam repo): fon dari `VIDEO_3D/fonts/` dan `@fontsource/baloo-2` (npm), icon `i01.png`…, sticker blazer `b01.png`… dan `b19L.png` (versi besar), semua latar lutsinar.

## Wajib setiap poster (Momyizz, 21 Dis 2026)
- Setiap slaid ada ayat kecil **"Gambar hanya ilustrasi sahaja."** (di bawah footer IG | WhatsApp, dalam frame selamat).
- Selain kapsyen IG + Threads, sediakan **kapsyen Facebook** yang mengandungi ayat ini (tepat):
  ```
  Nak dapatkan produk, tekan sini👇👇👇
  www.wasap.my/60134207292/fbg
  ```
- Sediakan juga **ayat komen pin** yang pendek (1 baris ikut produk) beserta ayat dan pautan yang sama di atas, untuk dipin di ruang komen.
- **Sticker poster produk + footer (Momyizz, 21 Dis):** SATU sticker sahaja, `AMWAY_BRAND/STICKERS/23-purple-peluk-tubuh.png` (gaya sticker 3D berbingkai putih tebal), diletak di **bawah tengah** setiap slaid dalam footer. Info Momyizz dua baris di kiri dan kanan gambar: kiri `INSTAGRAM` / `@empayarbiz_momyizz` (+ ayat ilustrasi di bawahnya), kanan `WHATSAPP` / `013-420 7292` (pill slide seterusnya di atasnya). Pose purple lain (24–27) boleh dipilih ikut isi poster. Footer dalam frame selamat, tidak tutup ayat, kad atau produk.
- **Kapsyen TikTok (Momyizz, 21 Dis):** setiap poster juga ada kapsyen TikTok yang ringkas tapi padat info (hook 1 baris, 4–6 ✅ fakta rasmi, "Swipe sampai habis 👉" + CTA link bio / WhatsApp, penafian ilustrasi, 4–5 hashtag termasuk #fyp), dengan butang Salin dalam galeri.
