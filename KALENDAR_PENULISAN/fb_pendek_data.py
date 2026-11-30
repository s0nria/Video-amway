# -*- coding: utf-8 -*-
"""Versi pendek teks untuk post Facebook berlatar warna.

Facebook hanya membenarkan latar warna untuk teks pendek (lebih kurang 130 aksara atau kurang).
Setiap entri: tema hari -> (13:00 info ringkas, 15:00 pertanyaan, 21:00 info penting / alert).
Tips 17:30 tidak perlu: di Facebook ia dipost sebagai carousel tips.
Hari 1-8 tiada versi pendek kerana sudah dipost. Jalankan bina.py selepas edit (had 130 aksara disemak).
"""

HAD_FB = 130

FB_PENDEK = {
 "Papan pemotong & kain lap": (
  "Papan pemotong kayu atau plastik? Dua-dua ok 🔪 Yang penting: basuh dengan air panas & sabun lepas setiap guna.",
  "Apa paling susah nak jaga dapur bersih bila balik kerja dah penat? 🧽 Komen jujur 👇",
  "Ada alahan makanan dalam keluarga? Guna papan & pisau berasingan untuk kacang, makanan laut & telur ⚠️"),
 "Berapa jam tidur ibu & anak": (
  "Tidur kini antara 8 perkara utama kesihatan jantung (AHA 2022) ❤️🌙 Sama penting dengan makan & bergerak.",
  "Ibu-ibu, bila anak tidur lewat malam sekolah, apa yang paling korang risau? 🌙",
  "Mata berat masa memandu? Berhenti di tempat selamat & rehat ⚠️ Tingkap terbuka atau radio kuat tak membantu."),
 "Kesilapan dapur yang biasa": (
  "Jangan basuh ayam mentah di sinki 🍗 Percikan air bawa bakteria ke sekeliling. Masak sampai masak sempurna. (USDA)",
  "Jujur: korang masih basuh ayam mentah dalam sinki? 🙈 Ya / Kadang-kadang / Dah berhenti",
  "Cirit-birit berdarah, demam tinggi atau muntah sampai tak boleh minum? Terus ke klinik ⚠️ (CDC)"),
 "Panaskan bekal dalam bekas plastik": (
  "'Microwave safe' bermaksud bekas direka untuk microwave 🍱 Tiada label? Pindah dulu ke pinggan kaca.",
  "Apa yang buat korang masih panaskan bekal dalam bekas plastik? 🍱 Komen 👇",
  "Bekas plastik retak, melengkung, berubah warna atau berbau? Masa untuk tukar ⚠️"),
 "Skrin & cahaya malam": (
  "Cahaya skrin waktu malam boleh tekan melatonin, hormon yang buat kita mengantuk 📱🌙 (Harvard Health)",
  "Apa paling susah bila nak letak telefon di luar bilik waktu tidur? 📱",
  "Anak 6–12 tahun perlukan 9–12 jam tidur sehari (AASM) ⚠️ Cuba 'stesen cas keluarga' di ruang tamu."),
 "Bekal sihat ke pejabat": (
  "Nasi perang lebih tinggi serat daripada nasi putih 🍚 Tak biasa? Mula dengan campur separuh-separuh.",
  "Kalau ada bekal sihat siap dalam 1 minit, korang nak guna waktu bila? 🍱",
  "Bekal berkuah jangan dibiar lebih 2 jam di suhu bilik ⚠️ Ragu-ragu? Buang. (USDA)"),
 "Bilik tidur & posisi tidur yang bantu lena": (
  "Bilik tidur ideal: senyap, gelap, tenang & suhu selesa 🛏️ (CDC) Bilik korang dah cukup berapa?",
  "Korang tidur posisi apa? 😴 Telentang / mengiring kiri / mengiring kanan / meniarap",
  "Plaster mulut waktu tidur tengah viral ⚠️ Bukti masih sedikit & berisiko jika hidung tersumbat."),
 "Cara baca berita kesihatan (bahagian 2)": (
  "FDA: belum ada bukti tahap mikroplastik dalam makanan berisiko kepada manusia 🔬 Kajian diteruskan. Tak perlu panik.",
  "Dapat berita kesihatan menakutkan dalam group keluarga, apa perasaan pertama korang? 📱",
  "Berat turun tanpa sebab? Jangan anggap rezeki ⚠️ Jumpa doktor untuk pemeriksaan. (NHS)"),
 "Minum air cukup": (
  "Makin berumur, rasa dahaga makin kurang 👵🏻 Ingatkan mak ayah minum sedikit-sedikit sepanjang hari. (NHS)",
  "Kalau minum air cukup setiap hari, perubahan apa yang korang paling harap rasa? 💧",
  "Cuaca panas: pening, loya atau keliru boleh jadi tanda strok haba ⚠️ Dapatkan rawatan segera."),
 "Tidur sekejap (nap) 20–30 minit": (
  "Kajian NASA: nap kira-kira 26 minit, kewaspadaan juruterbang naik sehingga 54% 😴✈️",
  "Apa yang halang korang nak nap 20 minit masa rehat kerja? 😪",
  "Mengantuk teruk setiap hari walaupun tidur cukup? Jumpa doktor, jangan terus tambah kopi ⚠️"),
 "Cabaran Air 7 hari": (
  "Purata 66 hari untuk tabiat baharu jadi automatik (Lally 2010) 🗓️ Tak sempurna tak apa, sambung esok.",
  "Siapa nak join #CabaranAirMomyizz 7 hari? 💧 Komen JOIN 🙋‍♀️",
  "Gangguan bekalan air? Simpan dalam bekas bersih bertutup & didihkan sebelum minum jika ragu ⚠️"),
 "Kafein & tidur": (
  "Kafein 6 jam sebelum tidur masih boleh kurangkan tidur, dan kita tak sedar ☕🌙 (kajian 2013)",
  "Bila tidur selalu terganggu, apa paling cepat terjejas: fokus, sabar atau selera? 😴",
  "Minuman tenaga tinggi kafein & gula ⚠️ Hamil, menyusu atau ada masalah jantung? Rujuk doktor dulu."),
 "Usus & otak saling berhubung": (
  "WHO saran 25g serat sehari dari makanan, dan 400g sayur & buah 🌾🥦",
  "Apa paling susah nak cukupkan sayur & buah setiap hari? 🥦",
  "Sembelit berpanjangan atau darah dalam najis? Jumpa doktor, jangan bergantung pada teh 'detoks' ⚠️"),
 "Sarapan untuk otak: telur, oat & bijirin": (
  "Kuning telur kaya kolin, yang badan guna untuk hasilkan asetilkolin, penting untuk ingatan 🥚 (NIH)",
  "Kalau masa tak jadi masalah, sarapan ideal korang apa? 🍳",
  "'Pil minda' banyak dijual ⚠️ Semak nombor MAL. Tiada pil ganti tidur, makanan seimbang & bergerak."),
 "Makanan untuk otak: omega-3 & ikan tempatan": (
  "DHA (omega-3) antara lemak utama dalam otak & mata 🐟 Sumber terbaik: ikan kembung, sardin. (NIH)",
  "Ibu-ibu, bila anak tolak makan ikan, apa yang korang rasa? 🐟",
  "Makan ubat cair darah? Tanya doktor sebelum ambil minyak ikan / omega-3 ⚠️ (NIH)"),
 "Jantung, otak & tidur: rumusan siri": (
  "8 perkara jantung & otak (AHA): makan, gerak, tanpa rokok, tidur, berat, tekanan darah, gula, kolesterol ❤️🧠",
  "Daripada siri Tidur, Otak & Usus, tabiat mana yang korang dah mula? 🙋‍♀️",
  "1 dalam 2 yang ada kolesterol tinggi tak tahu (NHMS 2023) ⚠️ Satu ujian darah boleh beri jawapan."),
 "Usus: 'otak kedua' & tempat nutrien diserap": (
  "Kebanyakan nutrien dari makanan diserap di usus kecil 🍽️ Jaga usus = jaga cara badan dapat nutrien. (NIDDK)",
  "Perut korang selalu rasa macam mana lepas makan: selesa, kembung atau mengantuk? 🤔",
  "Sakit perut berulang atau darah dalam najis? Jumpa doktor, jangan teka sendiri ⚠️"),
 "Probiotik vs prebiotik vs makanan fermentasi": (
  "Probiotik = bakteria baik hidup. Prebiotik = 'makanan' untuk bakteria baik 🦠🍌",
  "Makanan fermentasi apa yang selalu ada di rumah korang? Tempe, yogurt, jeruk? 🥢",
  "Baru habis antibiotik? Habiskan dos & tanya doktor dulu sebelum ambil probiotik ⚠️"),
 "Pemakanan usus sihat: 30 jenis tumbuhan seminggu": (
  "Makan 30 jenis tumbuhan seminggu dikaitkan dengan bakteria usus lebih pelbagai 🌿 (kajian 2018)",
  "Nak tambah satu tumbuhan baru minggu ni: kekacang, ubi, ulam atau buah tempatan? 🥬",
  "Tambah serat perlahan-lahan & minum air cukup supaya perut tak kembung ⚠️"),
 "Dinding usus & 'leaky gut': fakta vs viral": (
  "'Leaky gut syndrome' tengah viral, tapi belum diiktiraf sebagai diagnosis perubatan 🔬",
  "Pernah hampir beli produk sebab video 'leaky gut' viral? Jujur je 🙈",
  "Ubat tahan sakit jenis NSAID kerap diambil boleh ganggu lapisan perut & usus. Ikut dos ⚠️ (NHS)"),
 "Protein tumbuhan & usus: soya, tempe, kekacang": (
  "Tempe, tauhu & kekacang: protein dan serat sekali gus 🫘 Serat jadi 'makanan' bakteria baik.",
  "Protein tumbuhan mana paling selalu ada dalam menu keluarga korang? 🍽️",
  "Alahan soya? Baca label setiap produk. Bengkak bibir atau sesak nafas = kecemasan ⚠️"),
 "Flora intim wanita: bakteria baik yang jaga keseimbangan": (
  "Faraj yang sihat ada bakteria baik (Lactobacillus) yang kekalkan persekitaran berasid 🌸 (Cleveland Clinic)",
  "Ada soalan kesihatan intim, korang biasanya: simpan sendiri, Google atau terus tanya doktor? 🌸",
  "Keputihan berubah warna / bau, gatal atau pedih? Jumpa doktor, jangan rawat sendiri ⚠️"),
 "Kebersihan intim: kurang produk, lebih selesa": (
  "Faraj membersih diri secara semula jadi 🌸 Douching tak disarankan, boleh ganggu bakteria baik. (NHS)",
  "Apa yang buat korang rasa 'kena guna' produk pencuci intim? 🤔 Komen jujur 👇",
  "Demam tinggi tiba-tiba, ruam atau muntah semasa guna tampon? Tanggalkan & dapatkan rawatan segera ⚠️"),
 "Kranberi: fakta vs mitos": (
  "Kranberi sangat masam, sebab itu banyak jus kotak ditambah gula 🍒 Baca label dulu.",
  "Dengar 'kranberi untuk wanita', korang rasa: keliru, pernah cuba atau nak tahu fakta? 🍒",
  "Pedih kencing, demam atau sakit pinggang? Jumpa doktor. Jus kranberi bukan rawatan ⚠️"),
 "Bila wanita perlu jumpa doktor & saringan serviks": (
  "Kanser serviks boleh dikesan awal melalui Pap smear & ujian HPV, sebelum ada simptom 🩺 (KKM)",
  "Bila korang nak buat saringan seterusnya? 📅 Bulan ni / 3 bulan lagi / dah buat tahun ni 👇",
  "Darah selepas hubungan atau selepas menopaus bukan perkara biasa. Jumpa doktor ⚠️"),
 "Rutin harian wanita sihat: usus, tidur, air & gerak": (
  "Kesan probiotik bergantung pada strain 🦠 Label yang jelas nyatakan nama strain memudahkan pilihan. (NIH)",
  "Kalau rutin lebih teratur, korang nak rasa apa: bertenaga, selesa, lena atau yakin? 🌸",
  "Hamil, menyusu atau ambil ubat? Tanya doktor dulu sebelum mula apa-apa supplemen ⚠️"),
 "Pewarna, pemanis & MSG: fakta vs viral": (
  "WHO (2023) tidak syorkan pemanis tiruan untuk kawal berat badan 💧 Air kosong tetap terbaik.",
  "Korang baca label sebelum beli snek anak? 🛒 Selalu / kadang-kadang / tak pernah",
  "Anak lebih hiperaktif lepas snek berwarna terang? Kurangkan & perhatikan ⚠️ Risau? Rujuk doktor."),
 "Media sosial, notifikasi & anak": (
  "Remaja guna media sosial lebih 3 jam sehari: risiko simptom depresi 2 kali ganda 📱 (US Surgeon General)",
  "Semak Screen Time: berapa jam korang guna telefon semalam? 📱👇",
  "Anak sangat marah atau murung tanpa gajet, berlarutan? Dapatkan bantuan profesional ⚠️"),
 "Jaga otak dari sekarang: 14 faktor demensia": (
  "Lancet 2024: 14 faktor risiko demensia boleh diubah, hampir 45% kes berpotensi dicegah atau dilewatkan 🧠",
  "Bila kali terakhir ibu bapa korang periksa pendengaran atau mata? 👂👀",
  "Lupa makin kerap sampai ganggu harian bukan sekadar 'faktor umur' ⚠️ Bawa jumpa doktor."),
}

# Siri Kulit & Facial Spa (Disember 2026)
FB_PENDEK.update({'Kulit kusam hujung tahun: aircond, tidur lewat & stres': ('Udara aircond yang kering boleh buat kulit rasa ketat 🥶 Pelembap lepas cuci muka bantu kunci kelembapan. (AAD)',
                                                            'Kulit korang hujung tahun ni: kusam, kering, berminyak atau okay je? 👇',
                                                            'Kulit merekah, berdarah atau gatal berpanjangan? Jumpa doktor kulit ⚠️'),
 'Cara cuci muka yang betul: 60 saat & air suam': ('Cuci muka 2 kali sehari & lepas berpeluh. Air suam, hujung jari, tepuk kering 🧼 (AAD)',
                                                   'Apa paling buat korang malas cuci muka malam? 😴 Komen jujur 👇',
                                                   'Pedih atau merah setiap kali guna pencuci tertentu? Berhenti & jumpa doktor ⚠️'),
 'Di sebalik tabir: sesi facial di rumah Momyizz': ('Produk kulit baharu? Uji dulu di kawasan kecil sebelum sapu satu muka 🧴 (AAD)',
                                                    "Ibu-ibu, bila kali terakhir korang ada 'me time'? 💛",
                                                    'Kulit luka atau baru buat laser / peel? Tunggu nasihat doktor sebelum facial ⚠️'),
 'Soalan paling kerap tentang facial di rumah': ('Kulit sensitif pun boleh dijaga, cuma pilih produk teliti & uji dulu di kawasan kecil 🌸 (AAD)',
                                                 'Nak cuba facial di rumah, apa paling korang risau: kebersihan, kulit sensitif atau masa? 👇',
                                                 "Krim 'cerah segera' tanpa notifikasi KKM boleh mengandungi merkuri. Semak dulu ⚠️")})
FB_PENDEK.update({
 "Toner: perlu ke tak?": (
  "Toner digunakan selepas cuci muka, sebelum serum & pelembap. Pilih ikut jenis kulit 💧",
  "Jujur: korang guna toner? Setiap hari / kadang-kadang / tak pernah 👇",
  "Pedih, panas atau merah setiap kali guna toner baharu? Berhenti & jumpa doktor kulit ⚠️"),
 "Susunan skincare: dari nipis ke pekat": (
  "Susunan skincare: nipis ke pekat. Pagi, SPF jadi langkah terakhir ✨",
  "Rutin skincare korang berapa langkah? 1–2 / 3–4 / 5 ke atas 👇",
  "Terlalu banyak produk aktif serentak boleh pedihkan kulit. Kurangkan langkah ⚠️"),
})
FB_PENDEK.update({'Kulit sensitif: patch test & bila perlu jumpa doktor kulit': ('Produk baharu? Uji di lengan bawah 2 kali sehari selama 7–10 hari dulu 🌸 (AAD)',
                                                                'Kulit korang jenis apa: sensitif, berminyak, kering atau kombinasi? 👇',
                                                                'Bengkak bibir / mata atau sesak nafas lepas guna produk? Kecemasan, dapatkan rawatan ⚠️'),
 'Masker muka: berapa kerap & cara betul': ('Masker DIY lemon atau ubat gigi boleh pedihkan kulit. Ikut label, bukan trend 🍋 (AAD)',
                                            'Korang pakai masker berapa kerap? Setiap hari / seminggu sekali / jarang 👇',
                                            'Pedih kuat atau ruam semasa pakai masker? Tanggalkan & bilas segera ⚠️'),
 'Facial di rumah vs di spa: apa bezanya': ('Masa rehat untuk diri sendiri bukan kemewahan, tapi keperluan ibu 💛',
                                            'Ibu-ibu, apa paling susah nak luangkan masa untuk diri sendiri? 👇',
                                            'Sedih atau tertekan berpanjangan selepas bersalin? Ceritakan kepada doktor ⚠️'),
 'SPF setiap hari, termasuk selepas facial': ('SPF 30+ spektrum luas setiap hari, sapu semula setiap 2 jam di luar ☀️ (AAD)',
                                              'Jujur: korang sapu SPF setiap hari? Ya / bila keluar je / selalu lupa 👇',
                                              'Tahi lalat berubah saiz, warna atau bentuk? Jumpa doktor ⚠️'),
 'Hadiah hujung tahun: sesi facial untuk ibu & kawan': ('Kajian awal: hadiah berbentuk pengalaman cenderung lebih lama diingati 🎁',
                                                        "Siapa korang nak belanja 'me time' hujung tahun ni? Tag dia 👇",
                                                        'Banyak baucar palsu musim hujung tahun. Jangan kongsi OTP ⚠️'),
 'Rutin kulit 5 minit malam untuk ibu sibuk': ('Jangan tidur dengan mekap: ia boleh sumbat liang pori 🌙 (AAD)',
                                               'Malam semalam: cuci muka dulu, terus tidur, atau tidur dengan mekap? 🙈',
                                               'Mata merah, gatal atau bengkak lepas guna mekap mata? Berhenti guna ⚠️'),
 'Kulit dari dalam: tidur, air & pemakanan': ('Badan tak boleh hasilkan vitamin C sendiri, sedangkan ia perlu untuk kolagen 🍊 (NIH)',
                                              'Mana paling susah: tidur cukup, air cukup atau makan sayur? 👇',
                                              'Jerawat teruk berparut? Jumpa doktor kulit ⚠️'),
 'Kesilapan skincare paling biasa': ('Picit jerawat boleh tolak bakteria lebih dalam & tinggal parut 🙈 (AAD)',
                                     'Kesilapan skincare mana korang pernah buat? Komen nombor 1–5 👇',
                                     'Kosmetik tanpa notifikasi KKM boleh mengandungi merkuri. Semak dulu ⚠️'),
 'Kulit untuk majlis & cuti sekolah: persediaan 7 hari': ('Seminggu sebelum majlis: jangan cuba produk baharu. Kekal dengan yang biasa 🎉',
                                                          'Majlis apa korang ada bulan ni? Kenduri, sekolah, pejabat? 👇',
                                                          'Jerawat bengkak & bernanah? Jangan picit, jumpa doktor ⚠️'),
 'Azam kulit 2027 & refleksi akhir tahun': ('Tabiat baharu ambil purata 66 hari untuk jadi automatik (Lally, 2010) ✨',
                                            'Tahun depan nak Momyizz kupas apa lebih banyak? Pemakanan, usus, kulit, rutin wanita? 👇',
                                            'Ambil supplemen ikut dos label & beritahu doktor tentang ubat lain ⚠️')})
