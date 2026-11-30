# Prompt Edit Video — Momyizz

Prompt siap guna untuk edit video Amway Momyizz dengan Claude (FFmpeg + HyperFrames).
Ditulis semula untuk Momyizz: ikut `AMWAY_BRAND/BRAND.md`, `PRODUCTION_STANDARD.md` dan gaya dalam `GAYA_EDIT_RUJUKAN.md` (Gaya A, B, C).
Idea asal diilhamkan dari sebuah prompt bank (Notion "BONUS : PROMPT BANK"); teks di sini ditulis semula dan dipilih untuk Amway sahaja. Salinan penuh asal: `PROMPT_BANK_ASAL.md` (repo private sahaja; peraturan Amway dalam fail ini tetap mengatasi).

**Cara guna:** salin satu prompt asas (bahagian 1–5), ganti `[…]`, tambah satu baris `Style:` (bahagian 6) dan beberapa ayat tambahan (bahagian 7) jika perlu.
Skill `edit-video` akan sesuaikan prompt ikut video yang diberi: tempoh, topik, produk dan gaya.

---

## 0. Asas Momyizz (sentiasa terpakai, tak perlu ditaip)
Setiap edit secara automatik:
- 9:16, 1080×1920, 30 fps. Teks dalam kawasan selamat **x 60–940, y 160–1440**. Jangan tutup muka.
- Tanda nama **@empayarbiz_momyizz** di penjuru kanan atas sepanjang video.
- Font: Fredoka (tajuk/hook), Nunito ExtraBold (sari kata), Caveat (nota tangan, sekali-sekala). Warna: palet `BRAND.md` (Krim, Kertas, Dakwat, Sage, Kayu).
- Audio: suara puncak ~−6 dB / −14 LUFS, muzik 18–24 dB bawah suara, SFX lembut di bawah suara.
- Peraturan Amway (post awam): nama produk/jenama TIDAK dalam sari kata atau teks skrin; tiada harga RM, "percuma/free", "stok terhad", dakwaan perubatan, janji hasil atau dakwaan pendapatan. Botol boleh kelihatan dalam rakaman sendiri.
- Sentiasa tunjuk **preview / bingkai kontak dulu**, render final selepas Momyizz setuju.

---

## 1. Prompt induk

### 1.1 Induk penuh
```
Edit [fail] jadi reel 9:16 Momyizz guna HyperFrames, ikut Gaya [A/B/C].
1. Transkrip dulu.
2. Buang senyap lebih 0.25 saat, ayat berulang dan tergagap.
3. Pilih ayat paling buat orang tertanya-tanya, letak sebagai hook dalam 3 saat pertama.
4. Potong atau zoom punch-in setiap 2.5–4 saat bila sesuai.
5. Sari kata 1–4 perkataan pada satu masa, satu kata kunci berwarna aksen.
6. SFX lembut, muzik [mood] perlahan atau tiada muzik. Suara mesti jelas.
7. Jangan potong ayat separuh atau tutup muka.
8. Perkataan yang dah keluar sebagai grafik tak perlu diulang dalam sari kata.
9. Preview dulu, jangan render final.
```

### 1.2 Induk ringkas
```
edit [fail] gaya [A/B/C], transkrip dulu, buang pause & ulang,
hook 3 saat pertama, sari kata pendek, sfx lembut bawah suara,
preview dulu jangan render
```

### 1.3 "Belum tahu nak minta apa"
```
Tengok [fail] dulu, jangan edit. Beritahu: (1) mesej utama, (2) 3 pilihan hook,
(3) gaya A/B/C yang sesuai dan kenapa, (4) bahagian yang patut dibuang.
Lepas Momyizz pilih, baru edit.
```

---

## 2. Talking head & cerita

### 2.1 Talking head pasal topik kesihatan / lifestyle  → Gaya A atau B
```
Edit [fail]: Momyizz cakap pasal [topik]. Transkrip, buang pause, pindah ayat paling
curious ke depan. Setiap kata kunci dapat grafik kecil di ruang atas kepala.
Fakta kesihatan: tunjuk sumber kecil di bawah (WHO/KKM/NIH/jurnal) + label bukti.
Preview dulu.
```

### 2.2 Cerita peribadi + pengajaran  → Gaya B
```
Edit [fail] jadi storytelling: hook (momen paling kuat) > latar > titik perubahan > pengajaran.
Bahagian kenangan lama: warna pudar + grain lembut. Ayat pengajaran jadi teks besar di hujung.
Muzik lembut, emosi. Preview dulu.
```

### 2.3 Tips / listicle ("3 cara…")  → Gaya A
```
Edit [fail]: [3] tips pasal [topik]. Setiap tip baru: nombor besar + tajuk pendek,
progress kecil di atas (1/3, 2/3, 3/3). Hook: "[ayat hook]".
Hujung: ringkasan semua tip dalam satu skrin. Preview dulu.
```

### 2.4 Rutin harian / day in the life  → Gaya B
```
Klip dalam [folder]: susun ikut masa (pagi > petang > malam), label masa & tempat setiap babak.
Montaj laju untuk rutin, kekalkan bahagian Momyizz bercakap. Hook: momen paling menarik.
Tulis plan dulu, tunggu "go".
```

### 2.5 Sebelum / selepas rutin  → Gaya C (before and after)
```
Edit [fail sebelum] + [fail selepas]: 3 saat "sebelum", sapuan before/after, kemudian "selepas".
Label SEBELUM / SELEPAS. Tambah penafian kecil "Pengalaman individu mungkin berbeza".
Tiada janji hasil atau tempoh hasil. Preview dulu.
```

### 2.6 Klip podcast / sembang  → Gaya B
```
Dari [fail], cari [3] bahagian 30–60 saat yang boleh berdiri sendiri. Untuk setiap satu:
crop 9:16 pada orang yang bercakap, sari kata besar, tajuk hook di atas.
Senaraikan masa mula/tamat dulu, tunggu setuju.
```

### 2.7 Komen / react trend  → Gaya B
```
Edit [fail]: Momyizz react pada [trend]. Tangkap layar / tajuk trend dalam kad di atas,
muka di bawah. Jangan guna footage orang lain, guna tangkap layar atau ilustrasi.
Pendapat utama jadi teks besar. Preview dulu.
```

---

## 3. Produk & soft-sell (post awam)

### 3.1 Produk penyelesai masalah  → Gaya A atau B
```
Edit [fail]: masalah [masalah audiens] > amalan yang Momyizz buat > produk dalam rutin (botol kelihatan).
Tonjol [1–3] key selling dari KEY_SELLING.md sebagai ikon + teks pendek, TANPA nama produk di skrin.
Tiada harga. CTA lembut: "Komen [PERKATAAN]". Preview dulu.
```

### 3.2 Unboxing / buka pesanan  → Gaya A
```
Klip [fail]: laju bahagian buka kotak, slow-mo sedikit bila produk mula kelihatan, SFX pop lembut.
Label item ikut ciri (cth. "protein soya", "serat"), bukan nama jenama.
Hujung: semua item dalam satu bingkai. Preview dulu.
```

### 3.3 Testimoni (hanya yang diberi pelanggan)  → Gaya B
```
Edit [fail] testimoni [nama, dengan izin]. Buang tergagap, simpan ayat paling ikhlas.
Nama sebagai lower-third. Ayat paling kuat dalam kad petikan besar.
Wajib penafian "Pengalaman individu mungkin berbeza". Jangan tambah dakwaan yang tidak disebut. Preview dulu.
```

### 3.4 FAQ (jawab soalan)  → Gaya B
```
Edit [fail]: soalan "[soalan]" muncul dulu sebagai gelembung chat masuk.
Jawapan Momyizz dengan poin utama sebagai teks. Hujung: "Ada soalan lain? Komen bawah." Preview dulu.
```

### 3.5 Cara guna / resipi (cth. shake, minuman)  → Gaya A
```
Klip dalam [folder]: bahan + sukatan di awal, label langkah (Langkah 1: …).
Laju bahagian tunggu, slow-mo hasil akhir. Hujung: "Simpan video ni". Tiada nama jenama di skrin. Preview dulu.
```

### 3.6 Senaman ringkas  → Gaya A
```
Edit [fail]: nama gerakan di atas + pemasa / kiraan rep, tanda ✓ / ✗ untuk teknik betul/salah.
Muzik bertenaga ikut beat. Hujung: ringkasan semua gerakan. Preview dulu.
```

### 3.7 Recap event / training  → Gaya C (photo wall, counter)
```
Klip dalam [folder] dari [event]: recap [60] saat, montaj ikut beat, momen ucapan/gelak/tepukan,
2–3 petikan peserta (dengan izin). Tajuk + tarikh di awal. Tiada dakwaan pendapatan.
Tulis plan dulu, tunggu "go".
```

---

## 4. Tutorial skrin

### 4.1 Skrin telefon
```
Edit rakaman skrin [fail] jadi tutorial mudah: suara asal kekal, riak tekan + klik lembut,
zoom licin pada butang yang diterangkan, label Step 1, Step 2…, buang loading panjang.
Kabur / buang maklumat peribadi di skrin. Preview dulu.
```

### 4.2 Explainer diagram  → Gaya A
```
Edit [fail]: Momyizz terangkan [konsep]. Perbandingan = jadual / split screen.
Proses = diagram langkah. Nombor = count-up. Visual bersih, kad Kertas atas Krim. Preview dulu.
```

---

## 5. Tanpa rakaman (faceless)

### 5.1 Explainer dari teks
```
Buat video faceless 9:16 [45] saat pasal [topik]. Tulis skrip Bahasa Melayu santai dulu
(orang pertama "Momyizz", panggil "korang") dan tunjuk. Lepas setuju: grafik animasi setiap poin
+ muzik perlahan. Fakta bersumber. Preview dulu.
```

### 5.2 Kad petikan / quote
```
Video 9:16 [10] saat untuk petikan: "[petikan]". Teks muncul perkataan demi perkataan,
Fredoka atas latar Krim, nama di bawah. Muzik ambient perlahan.
```

### 5.3 Infografik nombor
```
Motion graphic [15] saat untuk data: [data + sumber]. Count-up, carta naik, sorot nombor terbesar.
Palet BRAND.md. Sumber kecil di bawah.
```

### 5.4 Slideshow gambar
```
Gambar dalam [folder] jadi slideshow [30] saat: zoom perlahan, transisi ikut beat [mood],
tajuk "[tajuk]" di awal.
```

### 5.5 Overlay latar telus (untuk CapCut)
```
Buat overlay latar telus: lower-third "[nama]" / "[label]", gaya [style], 4 saat.
Eksport .mov (ProRes 4444 / alpha) untuk diletak dalam CapCut.
```

---

## 6. Pek gaya (tambah satu baris `Style:`)
Semua guna palet & font Momyizz, cuma rasa visual berbeza. Tak pasti → `Style: pilih yang paling sesuai dengan mood, lain dari video sebelum ni.`

| Gaya | Sesuai untuk | Baris salin |
|---|---|---|
| Kaca kabur | tips, kesihatan, info | `Style: kad kaca kabur warna Kertas di ruang atas kepala, Fredoka tebal, gerakan licin, SFX lembut.` |
| Editorial | fakta bersumber, premium | `Style: editorial majalah, kad bab bernombor (No. 01), garis nipis Kayu, latar Linen.` |
| Cermin solek | kecantikan, penjagaan diri | `Style: lampu cermin solek di tepi skrin, tulisan gaya lipstik (Caveat) warna pilar Kecantikan, kilauan lembut.` |
| Scrapbook | rutin, cerita santai, keluarga | `Style: scrapbook, kertas koyak, selotep, sticker bulat, nota tangan Caveat, label lokasi.` |
| Gelembung chat | FAQ, cerita pelanggan | `Style: mesej ala WhatsApp keluar satu-satu ikut ucapan, bunyi notifikasi lembut.` |
| Sinema lembut | cerita, refleksi, motivasi | `Style: tepi filem dan grain lembut, tajuk serif krim, warna hangat.` |
| Retro 90an | dulu vs sekarang, nostalgia | `Style: garis scan VHS ringan, tarikh kamkorder di penjuru, warna pudar.` |
| Komik | ringan, keluarga, kanak-kanak | `Style: panel komik, titik halftone, gelembung cakap, kotak naratif Kayu.` |

Kesan Gaya C (scene text, cover story, paper cut, headline wall, before/after, kad CTA…) boleh disebut terus: `Tambah kesan scene text pada hook.`

---

## 7. Ayat tambahan (sambung di hujung prompt)

**Hook**
- `Beri 3 pilihan hook dulu, Momyizz pilih satu.`
- `Hook soalan yang buat orang rasa "eh, aku pun macam ni".`
- `Hook mula dengan hasil akhir, kemudian undur "beberapa jam sebelum…".`
- `Nombor besar dalam saat pertama.`
- `Teks hook besar 3 saat, kemudian mengecil jadi label.`

**CTA** (lembut, post awam)
- `Tutup dengan "Komen [PERKATAAN]", jelas tapi tak hard-sell.`
- `CTA "Follow untuk part 2" dengan anak panah.`
- `CTA "Simpan video ni" dengan ikon bookmark bergerak.`
- `Tiada CTA, tamat pada ayat terakhir.`

**Sari kata**
- `Sari kata ikut perkataan, kata kunci warna Kayu.`
- `Tiada sari kata, grafik sahaja.`
- `Betulkan ejaan: [nama / istilah].`
- `Sertakan fail .srt berasingan.`

**Audio**
- `Muzik [lofi / piano / ceria / sinematik] perlahan bawah suara.`
- `Tiada muzik, suara + SFX sahaja.`
- `Bersihkan bunyi bising latar dan kuatkan suara.`

**Visual**
- `Zoom punch-in pada ayat penting untuk sorok jump cut.`
- `B-roll / gambar bila Momyizz sebut [benda].`
- `Satu grafik utama pada satu masa, jangan sesak.`

**Format**
- `Maksimum [60] saat, buang yang tak penting.`
- `Buat juga versi 16:9 (YouTube/FB) dan 1:1 (feed).`
- `Saiz fail bawah [50] MB.`

**Privasi**
- `Kabur muka orang lain yang terlintas.`
- `Buang notifikasi / mesej peribadi di skrin.`
- `Sorok harga, nombor telefon atau alamat yang terlihat.`

---

## 8. Semakan & guna semula

**Semakan**
- `Kekalkan semua, cuma ubah: [saat 0:12, teks terlalu kecil].`
- `Buat versi baharu dengan grafik, gerakan dan SFX yang lain sama sekali. Simpan versi lama.`
- `Bahagian [tengah] rasa kosong, tambah grafik. Jangan ubah bahagian lain.`
- `Buang perkataan "[perkataan]" termasuk bunyinya, anjak grafik supaya masih tepat.`
- `Tukar ke Style [nama], kekalkan potongan dan masa.`
- `Rentak perlahan: pendekkan pause, tambah punch-in, sasar [45] saat.`

**Guna semula**
- `Dari video panjang ni, potong [3] short berasingan, setiap satu ada hook sendiri.`
- `Buat 2 versi hook berbeza untuk A/B test.`
- `Ambil bingkai paling ekspresif untuk cover dengan tajuk "[tajuk]".`
- `Tulis caption Threads / IG / FB ikut PENULISAN_PLATFORM.md.`
- `Jadikan template siri [nama siri]: simpan gaya, font, warna dan struktur.`

---

## 9. Bila ada masalah
- `Status sekarang: tengah buat apa, berapa langkah lagi?`
- `Sambung dari tempat berhenti, jangan mula semula.`
- `Error ni apa dan macam mana nak betulkan? Terangkan mudah.`
- `Render gagal: cari punca, betulkan, render semula, beritahu apa yang diubah.`
- `Fail terlalu besar: kecilkan bawah [50] MB tanpa jatuh kualiti banyak.`
- `Tak boleh buka preview: beri cara lain atau render preview kecil.`
- `Ada perubahan yang tak diminta: undo, kembali ke versi sebelum.`
