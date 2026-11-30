# -*- coding: utf-8 -*-
"""Blok Threads harian: 1 video 10 saat + 1 gambar dalam satu post.

Untuk setiap hari (9-50; Hari 1-8 sudah dipost; Hari 20-50 = 1-31 Disember):
  hook   : teks pendek atas skrin video 3D (tanpa nama produk)
  rakam  : idea video 10 saat jika rakam sendiri (produk sedang digunakan, close-up, bunyi asli)
  gambar : idea 1 gambar untuk dipasangkan
  teks   : teks harian yang dijadikan kapsyen Threads (0 = 13:00, 1 = 15:00, 2 = 17:30, 3 = 21:00)

Video 3D: VIDEO_3D/threads10.html (gambar produk asli + 3 key selling + CTA + penafian), render:
  node VIDEO_3D/render.js "threads10.html?h=10" 10 VIDEO_3D/threads/hari10.mp4
Peraturan: botol & jenama boleh kelihatan; nama produk TIDAK ditulis / disebut. Key selling dari KEY_SELLING.md.
"""

# 3 key selling ringkas setiap produk (disalin daripada PRODUK / AMWAY_BRAND/KEY_SELLING.md, tanpa nama produk)
CHIPS = {
 "bodykey": ["17g protein tumbuhan", "Hanya 6g gula, GI rendah", "Siap dalam 1 minit"],
 "dish": ["Sangat pekat", "Sikit je, buih banyak", "Ada aloe vera"],
 "espring": ["4 standard NSF/ANSI", "Kurangkan 170+ bahan cemar", "UV-C LED"],
 "soy": ["8g protein tumbuhan", "Bebas laktosa", "Tanpa pemanis tiruan"],
 "bioc": ["500mg vitamin C", "Dari ceri acerola", "1 tablet sehari"],
 "cleanser": ["Buang kekotoran & PM2.5", "Tak keringkan kulit", "pH seimbang"],
 "uv": ["SPF50+ / PA++++", "Spektrum luas", "Ringan, tak berminyak"],
 "omega": ["330mg omega-3 sebiji", "Salmon, bilis & sardin", "1 biji sehari"],
 "probiotik": ["6.3 bilion bakteria baik", "5 strain probiotik", "1 paket sehari"],
 "fos": ["2 serat larut prebiotik", "+ grape ferment", "Rasa sedap"],
 "kranberi": ["3 strain probiotik", "Inulin + FOS prebiotik", "150mg serbuk kranberi"],
}

GAMBAR_PRODUK = {
 "bodykey": "AMWAY_BRAND/PRODUK/bodykey-nutritious-meal-shake-banana.png",
 "dish": "AMWAY_BRAND/PRODUK/dish-drops-1l.png",
 "espring": "AMWAY_BRAND/PRODUK/espring-baharu.png",
 "soy": "AMWAY_BRAND/PRODUK/soy-protein-drink-450g.png",
 "bioc": "AMWAY_BRAND/PRODUK/bio-c-plus-60tab.png",
 "cleanser": "AMWAY_BRAND/PRODUK/artistry-balancing-jelly-cleanser.png",
 "uv": "AMWAY_BRAND/PRODUK/artistry-uv-protect-spf50.png",
 "omega": "AMWAY_BRAND/PRODUK/salmon-omega-complex.png",
}

THREADS = {
 9: ("Papan pemotong berminyak? 🔪", "Picit setitik sabun pekat atas span → gosok papan pemotong → buih banyak. Bunyi gosokan & air paip.", "Papan pemotong berdiri kering di rak, sinki bersih", 2),
 10: ("Malam lapar, nak yang ringan? 🌙", "Tuang 1 paket shake + air ke dalam botol → goncang → tuang ke gelas. Bunyi goncang.", "Meja malam: segelas shake + buku, lampu malap", 1),
 11: ("Lepas pegang ayam mentah… 🍗", "Basuh tangan & sinki: setitik sabun pekat, buih naik. Close-up tangan.", "Sinki & papan pemotong bersih, span bertarikh", 2),
 12: ("Tak nak beratur microwave? 🍱", "Pagi kalut: masukkan paket shake & botol dalam beg kerja, zip.", "Meja kerja: pinggan kaca + botol shake", 1),
 13: ("Depan skrin seharian? 💻", "Sapu pelindung matahari di belakang tangan, close-up tekstur ringan.", "Botol pelindung matahari sebelah laptop, cahaya tingkap", 0),
 14: ("Hari kalut tiada bekal? 🎒", "Isi beg bertebat: bekas bekal + paket shake + botol air.", "Bekal seminggu tersusun dalam peti", 1),
 15: ("Rutin 1 minit sebelum tidur ✨", "Cuci muka: close-up jelly di tapak tangan → berbuih lembut.", "Dulang skincare kemas sebelah sinki", 2),
 16: ("Label jelas, tanpa janji kosong 🔍", "Pusing kotak shake, zoom ke label nutrisi (6g gula, 17g protein).", "Kotak shake + nota 'baca label' tulisan tangan", 2),
 17: ("Botol air tak berusik lagi? 💧", "Isi gelas dari penapis air di dapur, slow-motion air jernih.", "Botol bertanda masa (10 pg, 12 tgh, 3 ptg)", 1),
 18: ("Bangun nap, terus segelas air 💧", "Tuang air dari penapis ke gelas, minum. Bunyi air.", "Gelas air + penggera 20 minit di telefon", 2),
 19: ("Cabaran air hari ke-? ✅", "Isi botol pagi dari penapis + tanda ✓ pada kertas cabaran.", "Kertas cabaran 7 hari ditampal di peti", 1),
 20: ("Pukul 4 petang, bukan kopi ☕➜🍌", "Tolak cawan kopi ke tepi, goncang shake dalam botol.", "Cawan kopi pagi vs botol shake petang", 2),
 21: ("Makan sihat tapi tak bermaya? 🍽️", "Tuang 1 paket shake + air dalam botol, goncang, tuang ke gelas sebelah pinggan sayur.", "Pinggan sayur, kekacang & gelas shake, pandangan atas", 2),
 22: ("Tak sempat makan sayur hari ni? 🥦", "Goncang shake, tuang ke gelas sebelah pinggan sayur.", "Pinggan sayur + gelas shake, pandangan atas", 1),
 23: ("Probiotik vs prebiotik? 🦠", "Tuang 1 paket probiotik terus atas lidah / dalam yogurt sejuk, close-up.", "Tempe, yogurt, pisang & paket probiotik di meja", 1),
 24: ("Sarapan otak, versi 1 minit 🧠", "Telur rebus atas meja + goncang shake, tuang ke gelas.", "Sarapan: telur, roti gandum, gelas shake", 1),
 25: ("30 jenis tumbuhan seminggu? 🌿", "Susun sayur, kekacang, rempah di meja, kira dengan jari; tabur serbuk serat dalam air.", "Senarai 30 tumbuhan di peti + bekas kekacang", 1),
 26: ("'Leaky gut' viral? 🧱", "Close-up pinggan serat + segelas air + paket probiotik, tangan tanda ✓ senarai amalan.", "Nota tulisan tangan: 5 amalan usus", 2),
 27: ("Keluarga jarang makan ikan? 🐟", "Ikan kembung di kuali + botol omega di meja makan.", "Hidangan ikan keluarga + botol omega", 1),
 28: ("Protein mesra usus 🫘", "Tempe garing di kuali, kemudian goncang minuman protein soya.", "Pinggan tempe, dal & sayur + botol minuman soya", 2),
 29: ("Tabiat sihat yang kekal 💛", "Susun 3 tabiat: botol air, kasut sukan, shake pagi.", "Senarai 3 tabiat tulisan tangan + shake", 1),
 # ---- Disember: Siri Wanita Sihat (11-15 Dis)
 30: ("Bakteria baik bukan di usus je 🌸", "Koyak 1 paket, tuang atas lidah / ke gelas air sejuk, close-up tangan.", "Gelas air sejuk + paket di meja solek, cahaya pagi", 0),
 31: ("Kurang produk, lebih selesa 🌸", "Susun seluar dalam kapas dalam laci, tutup laci perlahan.", "Rak bilik air ringkas: sabun tanpa pewangi, tuala bersih", 2),
 32: ("Jus kranberi kotak, sihat ke? 🍒", "Pusing kotak jus, zoom label gula; kemudian tuang paket 2g ke air sejuk.", "Kranberi segar vs jus kotak + nota 'makanan, bukan ubat'", 2),
 33: ("Bila kali terakhir buat saringan? 🩺", "Tulis tarikh temujanji saringan dalam kalendar dinding, close-up pen.", "Kalendar dinding + nota 'Pap smear / ujian HPV'", 1),
 34: ("Rutin pagi wanita, 1 minit 🌸", "Pagi: segelas air, 1 paket atas lidah, kasut jalan di pintu.", "Senarai rutin wanita tulisan tangan + paket", 2),
 # ---- Disember: konten November yang belum digunakan (16-31 Dis)
 35: ("Petang blur: haus atau lapar? 💧", "Isi gelas dari penapis air, kemudian goncang shake petang.", "Gelas air + botol shake di meja kerja pukul 4", 2),
 36: ("Air botol dalam bonet kereta? 🚗", "Isi botol keluli dari penapis air di dapur, slow-motion.", "Botol keluli berisi air di tempat duduk kereta", 2),
 37: ("Label snek anak, 10 saat 🛒", "Pusing tin minuman soya, zoom ke senarai ramuan.", "Snek berwarna terang vs label ramuan pendek", 2),
 38: ("Air minuman seisi keluarga 💧", "Anak isi gelas sendiri dari penapis air, close-up air jernih.", "Jadual tukar kartrij ditampal di peti", 2),
 39: ("Malas cuci muka malam? 🌙", "Picit jelly ke tapak tangan, buih lembut, bilas air suam.", "Dulang cuci muka 5 minit sebelah sinki", 2),
 40: ("SPF dalam rumah pun perlu? ☀️", "Sapu dua jari pelindung matahari, ratakan di belakang tangan dekat tingkap.", "Botol pelindung matahari di tepi tingkap", 2),
 41: ("Cuti sekolah: skrin atau main? 📱", "Letak telefon dalam bakul, goncang shake untuk snek petang.", "Bakul 'stesen cas keluarga' + gelas shake", 2),
 42: ("Rak skincare penuh, kulit kusam? ✨", "Cuci muka: jelly di tapak tangan, bilas air suam.", "Pinggan sayur berwarna + dulang cuci muka", 2),
 43: ("Tak sempat makan buah hari ni? 🍊", "Potong jambu batu, letak sebelah botol vitamin C.", "Bekas buah potong di aras mata dalam peti", 2),
 44: ("Vitamin C cegah selesema? 🤧", "Tuang air ke gelas sebelah tablet vitamin C & buah tempatan.", "Buah tempatan tinggi vitamin C tersusun", 1),
 45: ("Jaga otak dari sekarang 🧠", "Ikan kembung di kuali + botol omega di meja makan.", "Hidangan ikan keluarga + kasut jalan", 2),
 46: ("Minum teh terus lepas makan? 🍵", "Tolak cawan teh ke tepi, goncang shake pisang.", "Pinggan sayur hijau + gelas shake", 2),
 47: ("Dah berapa jam duduk hari ni? 🪑", "Bangun dari kerusi, regang, goncang shake.", "Penggera 'bangun & gerak' di telefon + shake", 2),
 48: ("Jalan 10 minit sekeluarga 👟", "Kasut keluarga di pintu, kemudian goncang shake lepas jalan.", "Kasut sekeluarga tersusun di pintu", 2),
 49: ("Latihan otot 5 minit di rumah 💪", "Squat dinding 5 saat, kemudian goncang shake.", "Botol air sebagai pemberat + gelas shake", 2),
 50: ("Terima kasih 2026 💛", "Buka kotak shake, susun paket, tulis azam 2027.", "Nota azam 2027 + kotak shake", 1),
}


# Disember disusun semula (30 Nov 2026: selang-seli facial spa). Hari 20+ dirujuk ikut KUNCI kalendar, bukan nombor hari,
# supaya susunan boleh berubah tanpa tulis semula. Hari 1-19 kekal ikut nombor hari.
_LAMA_KE_KUNCI = dict(zip(range(20, 51), ["T4", "U1", "T5", "U2", "N4", "U3", "U4", "T6", "U5", "T7", "C1", "C2", "C3", "C4", "C5",
                                          15, 19, "N3", 20, 16, 17, "N5", 28, 22, 23, "N6", 24, 25, 26, 27, 30]))
THREADS_KUNCI = {_LAMA_KE_KUNCI[d]: v for d, v in THREADS.items() if d >= 20}
THREADS = {d: v for d, v in THREADS.items() if d < 20}

# Siri Kulit & Facial Spa (Disember 2026)
CHIPS["facial"] = ['Cleanser ikut jenis kulit', 'Buang kekotoran & PM2.5', 'SPF50+ / PA++++']
THREADS_KUNCI.update({'F1': ('Kulit penat hujung tahun? 🌿', 'Cuci muka: jelly di tapak tangan → buih lembut → bilas air suam, close-up.', "Meja solek kemas + kad 'Slot facial Disember'", 2),
 'F2': ('Cuci muka 5 saat je? ⏱️', 'Timer 60 saat di telefon sambil urut cleanser di muka.', 'Tuala lembut berlipat + cleanser di sinki', 2),
 'F3': ('Sesi facial di rumah 🏡', 'Buka beg kit facial: tuala bersih, alat disanitasi, botol tersusun.', 'Kit facial tersusun atas tuala putih', 1),
 'F7': ('Kulit sensitif? Uji dulu 🌸', 'Sapu sedikit produk di lengan bawah, close-up, tulis tarikh.', 'Lengan dengan pelekat tarikh patch test', 2),
 'F9': ('Tak sempat ke spa? 🏡', 'Momyizz susun ruang facial kecil di ruang tamu pelanggan.', 'Ruang facial di rumah: tuala, bantal, kit', 1),
 'F10': ('SPF lepas facial ☀️', 'Sapu dua jari pelindung matahari di belakang tangan.', 'Botol pelindung matahari dekat tingkap', 2),
 'F11': ("Hadiah 'me time' untuk ibu 🎁", 'Bungkus kad hadiah sesi facial dengan reben.', 'Kad hadiah + bunga kecil', 1),
 'F12': ('Rutin malam 5 minit 🌙', 'Timer 5 minit: cuci muka, pelembap, tutup lampu.', 'Dulang skincare malam sebelah sinki', 2),
 'F16': ('Azam kulit 2027 ✨', "Tulis 'azam kulit 2027' di buku nota sebelah skincare.", 'Nota azam 2027 + skincare', 1),
 'F6': ('Soalan pasal facial di rumah? 📩', 'Scroll mesej soalan pelanggan (nama ditutup), kemudian senyum ke kamera.', 'Kad FAQ tulisan tangan + kit facial', 1)})
THREADS_KUNCI.update({
 "F4": ("Toner ni wajib ke? 💧", "Tuang toner ke tapak tangan, tepuk perlahan pada muka & leher.", "3 botol toner (label dipusing) + kapas", 2),
 "F5": ("Skincare berketul? ✨", "Susun botol skincare ikut tekstur di meja, tangan tunjuk susunan.", "Susunan skincare pagi vs malam, tulisan tangan", 2),
})
THREADS_KUNCI.update({'F8': ('Masker setiap hari, lagi bagus? 🧖\u200d♀️', 'Buka masker helai, letak pada muka selepas toner, close-up.', 'Masker helai + jam pasir 15 minit', 2),
 'F13': ('Skincare penuh rak, kulit kusam? 🥗', 'Potong jambu batu & betik, letak sebelah skincare.', 'Pinggan buah vitamin C + segelas air', 2),
 'F14': ('5 kesilapan skincare 🙈', 'Semak label notifikasi pada kotak produk, close-up.', 'Produk viral vs produk berlabel jelas', 1),
 'F15': ('Majlis minggu depan? 🎉', 'Tanda kalendar 7 hari, kemudian sapu SPF sebelum mekap.', 'Kalendar 7 hari + jemputan majlis', 2)})
