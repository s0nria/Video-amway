# -*- coding: utf-8 -*-
"""Pintu DM harian (langkah 1 insight platform, DISAHKAN pengguna 26 Nov 2026).

Masalah dari insight: ramai tengok, hampir tiada komen / lawatan profil / DM. Setiap hari ada "pintu":
  kata   : kata kunci komen (satu perkataan, huruf besar)
  bahan  : apa yang Momyizz hantar dalam DM (mesti sama dengan isi teks tips 17:30 hari itu)
  soalan, a, b : soalan A/B -> hujung video TikTok ("Komen 1 atau 2") + poll IG Stories
bina.py jana: baris pintu (Threads / FB / caption), komen pin TikTok, 3 bingkai IG Stories, templat balasan DM
(bahan = teks tips 17:30 + 1 soalan keadaan dari skrip prospek produk hari itu).
Hari 1-14 sudah dipost: tiada pintu. Peraturan: tiada 'percuma/free', tiada RM, tiada nama produk dalam teks awam.
"""

PINTU = {
 "Bilik tidur & posisi tidur yang bantu lena": ("LENA", "senarai semak bilik tidur yang bantu lena", "Korang tidur dalam bilik yang…", "Gelap gelita 🌑", "Ada lampu tidur 💡"),
 "Cara baca berita kesihatan (bahagian 2)": ("SEMAK", "senarai semak berita kesihatan sebelum share", "Dapat berita kesihatan dalam group, korang…", "Terus share 📲", "Semak dulu 🔍"),
 "Minum air cukup": ("AIR", "jadual minum air untuk ibu sibuk", "Air kosong korang sehari lebih kurang…", "Bawah 4 gelas 🥤", "6 gelas ke atas 💧"),
 "Tidur sekejap (nap) 20–30 minit": ("NAP", "cara nap 20 minit tanpa mamai", "Lepas nap, korang biasanya…", "Segar ⚡", "Lagi mamai 😵"),
 "Cabaran Air 7 hari": ("JOIN", "kertas cabaran air 7 hari", "Cabaran air 7 hari: korang…", "Nak join 🙋‍♀️", "Tengok dulu 👀"),
 "Kafein & tidur": ("KOPI", "jadual kopi mesra tidur", "Kopi terakhir korang selalunya pukul…", "Sebelum 2 petang ☕", "Lepas 4 petang 🌙"),
 "Usus: 'otak kedua' & tempat nutrien diserap": ("USUS", "4 tips bantu penghadaman harian", "Lepas makan, perut korang selalu rasa…", "Selesa 😌", "Kembung 🎈"),
 "Usus & otak saling berhubung": ("SERAT", "cara mudah cukupkan serat sehari", "Sayur & buah korang hari ni…", "Cukup 🥦", "Belum langsung 🙈"),
 "Probiotik vs prebiotik vs makanan fermentasi": ("PREBIOTIK", "senarai prebiotik yang ada di dapur", "Makanan fermentasi di rumah korang…", "Tempe / yogurt ada 🫘", "Tak ada langsung 🙈"),
 "Sarapan untuk otak: telur, oat & bijirin": ("SARAPAN", "menu sarapan otak 5 minit", "Sarapan korang pasukan mana?", "Telur 🥚", "Oat 🥣"),
 "Pemakanan usus sihat: 30 jenis tumbuhan seminggu": ("30", "senarai 30 tumbuhan untuk seminggu", "Seminggu korang makan berapa jenis tumbuhan?", "Bawah 10 🥲", "Lebih 20 🌿"),
 "Dinding usus & 'leaky gut': fakta vs viral": ("FAKTA", "5 amalan usus yang ada bukti", "Pernah hampir beli produk sebab video 'leaky gut'?", "Pernah 🙈", "Tak pernah ✅"),
 "Makanan untuk otak: omega-3 & ikan tempatan": ("IKAN", "resipi ikan kembung yang anak suka", "Anak korang makan ikan…", "Suka 🐟", "Tolak 🙅"),
 "Protein tumbuhan & usus: soya, tempe, kekacang": ("TEMPE", "4 idea protein tumbuhan bajet mesra", "Protein paling selalu di rumah korang?", "Ayam 🍗", "Tempe / tauhu 🫘"),
 "Jantung, otak & tidur: rumusan siri": ("TABIAT", "senarai semak 8 tabiat jantung & otak", "Tabiat paling susah nak kekal?", "Tidur awal 😴", "Bergerak 🏃‍♀️"),
 "Flora intim wanita: bakteria baik yang jaga keseimbangan": ("WANITA", "tips asas jaga keseimbangan flora intim", "Soalan kesihatan intim, korang biasanya…", "Simpan sendiri 🙈", "Tanya doktor 👩‍⚕️"),
 "Kebersihan intim: kurang produk, lebih selesa": ("SELESA", "senarai buat & elak kebersihan intim", "Pencuci intim: korang…", "Guna setiap hari 🧴", "Air biasa je 💧"),
 "Kranberi: fakta vs mitos": ("LABEL", "cara pilih minuman kranberi ikut label", "Jus kranberi kotak, korang rasa…", "Sihat 🍒", "Banyak gula 🍬"),
 "Bila wanita perlu jumpa doktor & saringan serviks": ("SARINGAN", "senarai persediaan sebelum Pap smear", "Pap smear terakhir korang…", "Dalam 3 tahun ✅", "Belum pernah 🙈"),
 "Rutin harian wanita sihat: usus, tidur, air & gerak": ("RUTIN", "rutin wanita sihat pagi sampai malam", "Rutin pagi korang…", "Teratur 🌸", "Kelam-kabut 😅"),
 "Dehidrasi & letih": ("LETIH", "tanda badan perlukan air", "Pukul 4 petang korang selalu…", "Capai kuih 🍩", "Minum air dulu 💧"),
 "Air botol plastik: kajian 2024": ("BOTOL", "3 cara simpan air botol yang betul", "Air botol dalam kereta korang…", "Selalu ada 🚗", "Tak pernah simpan ✅"),
 "Pewarna, pemanis & MSG: fakta vs viral": ("BACA", "cara baca label snek dalam 10 saat", "Sebelum beli snek anak, korang…", "Baca label 🔍", "Terus ambil 🛒"),
 "Air minuman keluarga": ("KARTRIJ", "jadual tukar kartrij penapis air", "Air minuman di rumah korang…", "Penapis 💧", "Masak / botol 🫖"),
 "Rutin kulit 5 minit": ("CUCI", "rutin cuci muka 5 minit", "Malam, korang…", "Cuci muka dulu 🧼", "Terus tidur 😴"),
 "SPF setiap hari": ("SPF", "cara sapu SPF yang cukup", "SPF bila duduk dalam rumah?", "Tetap sapu ☀️", "Tak perlu 🏠"),
 "Media sosial, notifikasi & anak": ("SKRIN", "tips bercakap supaya anak betul-betul dengar", "Screen time korang semalam?", "Bawah 3 jam 📱", "Lebih 5 jam 🙈"),
 "Kulit dari dalam": ("GLOWING", "pinggan glowing 5 komponen", "Kulit korang lebih ikut…", "Skincare 🧴", "Makanan 🥗"),
 "Vitamin C setiap hari": ("BUAH", "cara pastikan keluarga makan buah setiap hari", "Buah di rumah korang…", "Setiap hari ada 🍊", "Jarang 🙈"),
 "Mitos vitamin C": ("MITOS", "senarai buah tempatan tinggi vitamin C", "Vitamin C boleh cegah selesema?", "Boleh 🤧", "Tak pasti 🤔"),
 "Jaga otak dari sekarang: 14 faktor demensia": ("OTAK", "tips berjalan untuk otak & mood", "Ibu bapa korang periksa pendengaran?", "Tahun ni ✅", "Tak pernah 🙈"),
 "Vitamin C & zat besi": ("ZATBESI", "cara bantu penyerapan zat besi", "Lepas makan, korang terus minum…", "Teh / kopi ☕", "Air kosong 💧"),
 "Duduk terlalu lama": ("GERAK", "peringatan 'bangun & gerak' setiap jam", "Hari ni korang duduk lebih kurang…", "Bawah 6 jam 🚶‍♀️", "Lebih 8 jam 🪑"),
 "Gerak bersama keluarga": ("KELUARGA", "10 cara gerak sekeluarga tanpa gym", "Gerak sekeluarga, korang pilih…", "Jalan petang 👟", "Main di rumah 🏠"),
 "Kuatkan otot": ("OTOT", "3 latihan otot 5 minit tanpa alat", "Pernah buat latihan otot?", "Selalu 💪", "Belum pernah 🙈"),
 "Refleksi akhir tahun & azam 2027": ("2027", "senarai semak 10 tabiat untuk 2027", "Azam 2027 korang lebih kepada…", "Kesihatan 💚", "Kewangan 💰"),
}

# Hari saringan / tanpa produk: soalan pembuka DM umum (bukan skrip produk)
TANPA_PRODUK = {"Bila wanita perlu jumpa doktor & saringan serviks"}

# Profil: bio + post pin. [x] = isi dengan maklumat sebenar Momyizz (MENUNGGU: jangan reka).
BIO = {
 "TikTok": "Ibu [x] anak 🌿 Tips pemakanan & rutin sihat keluarga, tanpa panik.\nTanya Momyizz 👇",
 "Instagram": "Momyizz 🌿 ibu [x] anak\nKongsi pemakanan & rutin sihat keluarga, fakta bukan panik\n📌 Tips setiap hari · Tanya di DM\n👇 WhatsApp Momyizz",
 "Threads": "Ibu [x] anak. Kongsi tips pemakanan, usus sihat & rutin keluarga setiap hari 🌿 Fakta, bukan panik. DM untuk tanya.",
 "Facebook": "Momyizz 🌿 Ibu [x] anak yang kongsi tips pemakanan, usus sihat & rutin sihat keluarga setiap hari. Fakta dari sumber rasmi, bukan panik. Ada soalan? Mesej Momyizz atau klik link WhatsApp.",
}

KENALKAN = {
 "video": [
  ("0–3s", "Momyizz ke kamera, senyum, latar dapur", "Hai, Momyizz di sini 👋 Kenapa ibu [x] anak ni rajin kongsi pasal pemakanan?"),
  ("3–15s", "Gambar lama / babak penat, kalut pagi", "Dulu Momyizz selalu skip sarapan, penat sepanjang hari, dan mudah percaya berita kesihatan viral. [Cerita sebenar Momyizz]"),
  ("15–30s", "Momyizz susun sarapan, baca label, rakam konten", "Sekarang Momyizz belajar dari sumber rasmi, ubah tabiat sikit-sikit, dan kongsi apa yang betul-betul boleh dibuat oleh ibu sibuk."),
  ("30–40s", "Montaj konten: sarapan 5 minit, span, tidur, usus", "Kat sini korang akan jumpa tips sarapan, dapur, tidur, usus sihat & rutin wanita. Fakta, bukan panik."),
  ("40–45s", "Momyizz ke kamera", "Follow kalau nak tips setiap hari 🌿 Korang nak Momyizz kupas topik apa dulu? Komen 👇"),
 ],
 "threads": "Hai, Momyizz di sini 👋\n\nIbu [x] anak yang dulu selalu skip sarapan, penat sepanjang hari dan mudah percaya berita kesihatan viral.\n\nSekarang Momyizz kongsi setiap hari:\n🍳 sarapan & bekal ibu sibuk\n🦠 usus sihat\n😴 tidur & rehat\n🌸 rutin wanita\n\nSemua dari sumber rasmi. Fakta, bukan panik.\n\nKorang nak Momyizz kupas topik apa dulu? Komen 👇",
}
