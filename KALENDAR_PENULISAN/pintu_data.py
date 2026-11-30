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

# ================================================================ SIRI CERITA MOMYIZZ (personal branding, DISAHKAN pengguna 26 Nov 2026)
# Formula dari creator ABO yang Amway tonjolkan (@pramilla.ohlson, @tiannaoficial) + panduan Amway (be real, relatable, engage):
# satu misi jelas, kehidupan dulu bisnes kemudian, "kenapa mula" dari masalah sebenar, tiada dakwaan pendapatan / gaya hidup.
# [ ... ] = isi dengan fakta sebenar Momyizz (MENUNGGU: jangan reka). Post 5 (bisnes): Threads / IG / FB sahaja, BUKAN TikTok
# (garis panduan TikTok 24 Sep 2026 senaraikan MLM sebagai 'NOT ALLOWED'). Penerangan bisnes hanya dalam DM.
# Format setiap post: tajuk, bila (cadangan), platform, video (babak), carousel (slaid), teks (Threads / FB), caption, pintu (kata, bahan), dm.
TAG = "\n\n#Momyizz #CeritaMomyizz #IbuBekerja"

CERITA = [
{"n": 1, "tajuk": "Kenalkan Momyizz", "bila": "Jumaat 27 Nov, 18:30 · pin di semua platform",
 "platform": "TikTok · Reels · Facebook · Instagram · Threads",
 "nota": "Post pin utama. Rakam sendiri (muka & suara Momyizz) supaya orang kenal orang di sebalik akaun.",
 "video": KENALKAN["video"],
 "slaid": [
  "HAI, MOMYIZZ DI SINI 👋\nKenapa ibu [x] anak ni rajin kongsi pasal kesihatan?",
  "DULU\nSelalu skip sarapan, penat sepanjang hari, mudah percaya berita kesihatan viral. [Cerita sebenar Momyizz]",
  "SEKARANG\nBelajar dari sumber rasmi, ubah tabiat sikit-sikit, kongsi apa yang ibu sibuk betul-betul boleh buat.",
  "KAT SINI KORANG JUMPA\n🍳 Sarapan & bekal 5 minit\n🦠 Usus sihat\n😴 Tidur & rehat\n🌸 Rutin wanita",
  "MISI MOMYIZZ\nFakta kesihatan keluarga, bukan panik 🌿",
  "Follow untuk tips setiap hari 💛\nKorang nak Momyizz kupas topik apa dulu? Komen 👇",
 ],
 "teks": KENALKAN["threads"],
 "caption": "Hai, Momyizz di sini 👋 Ibu [x] anak yang kongsi tips pemakanan, usus sihat & rutin keluarga setiap hari. Fakta, bukan panik 🌿\n\nKorang nak Momyizz kupas topik apa dulu? Komen 👇" + TAG,
 "pintu": ("SARAPAN", "menu sarapan 5 minit ibu"),
 "dm": "Hai [nama] 😊 Terima kasih sudi kenal Momyizz! Ni menu sarapan 5 minit yang Momyizz janji:\n\n[tampal menu Sarapan 5 Minit Ibu]\n\nBoleh Momyizz tanya sikit: pagi [nama] biasanya sempat sarapan, atau terus kejar masa?"},

{"n": 2, "tajuk": "Kenapa Momyizz mula jaga kesihatan keluarga", "bila": "Ahad 29 Nov, 18:30",
 "platform": "TikTok · Reels · Facebook · Instagram · Threads",
 "nota": "Cerita peribadi MESTI benar. Gantikan setiap [ ... ] dengan kejadian sebenar. Tiada dakwaan produk sembuhkan apa-apa.",
 "video": [
  ("0–3s", "Momyizz duduk di meja dapur, pegang cawan, pandang kamera", "Ada satu hari yang buat Momyizz berubah. 🥺"),
  ("3–15s", "Gambar lama / babak semula: [kejadian sebenar]", "[Ceritakan detik sebenar: contoh anak selalu sakit, Momyizz sendiri letih teruk, atau keputusan pemeriksaan kesihatan]"),
  ("15–28s", "Momyizz tulis di buku nota", "Momyizz sedar, Momyizz tak boleh jaga keluarga kalau diri sendiri tak terjaga. Jadi Momyizz mula belajar, dari sumber rasmi."),
  ("28–40s", "Montaj: sarapan, botol air, kasut jalan", "Mula dengan perkara kecil: sarapan, air cukup, tidur awal sikit. Bukan sempurna, tapi konsisten."),
  ("40–45s", "Momyizz ke kamera, senyum", "Korang pula, apa yang buat korang mula jaga kesihatan? Komen 👇"),
 ],
 "slaid": [
  "KENAPA MOMYIZZ MULA 🌿\nSatu hari yang ubah segalanya",
  "SEBELUM\n[Keadaan sebenar Momyizz dulu]",
  "DETIK ITU\n[Kejadian sebenar yang buat Momyizz sedar]",
  "APA MOMYIZZ BUAT\nBelajar dari sumber rasmi. Mula dengan 1 tabiat seminggu.",
  "SEKARANG\n[Perubahan sebenar yang Momyizz rasa, tanpa janji hasil]",
  "Kalau korang pun tengah mula, Momyizz faham 💛\nKomen MULA untuk 3 tabiat pertama Momyizz",
 ],
 "teks": "Ada satu hari yang buat Momyizz berubah.\n\n[Ceritakan detik sebenar dalam 2–3 ayat]\n\nMasa tu Momyizz sedar: macam mana nak jaga keluarga kalau diri sendiri tak terjaga?\n\nJadi Momyizz mula dengan perkara kecil. Sarapan. Air cukup. Tidur awal sikit. Belajar dari sumber rasmi, bukan video viral.\n\nBukan sempurna, tapi konsisten. 🌿\n\nKorang pula, apa yang buat korang mula jaga kesihatan?",
 "caption": "Satu hari yang buat Momyizz berubah 🌿 Bukan sempurna, tapi konsisten.\n\nKorang pula, apa yang buat korang mula? Komen 👇" + TAG,
 "pintu": ("MULA", "3 tabiat pertama yang Momyizz ubah"),
 "dm": "Hai [nama] 😊 Terima kasih komen MULA! Ni 3 tabiat pertama yang Momyizz ubah:\n\n1️⃣ Sarapan walaupun 5 minit (telur, roti gandum, buah)\n2️⃣ Botol air di depan mata sepanjang hari\n3️⃣ Tidur 30 minit lebih awal, telefon di luar bilik\n\nSatu seminggu dulu, jangan semua sekali. Boleh Momyizz tanya: antara tiga ni, mana yang paling susah untuk [nama]?"},

{"n": 3, "tajuk": "Sehari dalam hidup Momyizz", "bila": "Khamis 3 Dis, 18:30",
 "platform": "TikTok · Reels · Facebook · Instagram · Threads",
 "nota": "Rakam klip 2–3 saat sepanjang hari sebenar. Produk boleh kelihatan dalam rutin, nama tak disebut. Tiada babak kereta / percutian / duit.",
 "video": [
  ("0–3s", "Jam loceng berbunyi, tangan tutup", "Sehari dalam hidup ibu [x] anak, versi Momyizz ☀️"),
  ("3–12s", "Sediakan sarapan 5 minit + bekal anak, hantar anak", "6:30 pg: sarapan 5 minit, bekal anak, kejar masa 😅"),
  ("12–22s", "Momyizz di meja: tulis nota, rakam konten, baca jurnal", "Siang: belajar & semak fakta kesihatan, siapkan konten untuk korang"),
  ("22–32s", "Jalan petang dengan anak, minum air", "Petang: jalan 10 minit dengan anak, segelas air"),
  ("32–40s", "Makan malam keluarga, kemudian Momyizz balas mesej", "Malam: makan bersama, balas soalan korang di DM 💬"),
  ("40–45s", "Lampu malap, Momyizz senyum", "Tak sempurna, tapi penuh 💛 Rutin korang macam mana? Komen 👇"),
 ],
 "slaid": [
  "SEHARI DALAM HIDUP MOMYIZZ ☀️\nIbu [x] anak",
  "6:30 PAGI\nSarapan 5 minit + bekal anak",
  "SIANG\nBelajar & semak fakta kesihatan, siapkan konten",
  "PETANG\nJalan 10 minit dengan anak + segelas air",
  "MALAM\nMakan bersama keluarga, balas soalan korang di DM",
  "Tak sempurna, tapi penuh 💛\nKomen RUTIN untuk jadual harian ibu sibuk",
 ],
 "teks": "Sehari dalam hidup Momyizz ☀️\n\n6:30 pg: sarapan 5 minit, bekal anak, kejar masa 😅\nSiang: belajar & semak fakta kesihatan, siapkan konten untuk korang\nPetang: jalan 10 minit dengan anak\nMalam: makan bersama, balas soalan korang di DM\n\nTak sempurna. Ada hari kalut, ada hari tenang. Tapi Momyizz pilih untuk konsisten dengan perkara kecil. 💛\n\nRutin korang macam mana?",
 "caption": "Sehari dalam hidup ibu [x] anak ☀️ Tak sempurna, tapi penuh 💛\n\nRutin korang macam mana? Komen 👇" + TAG,
 "pintu": ("RUTIN", "jadual harian ibu sibuk"),
 "dm": "Hai [nama] 😊 Terima kasih komen RUTIN! Ni jadual harian yang Momyizz guna:\n\n🌅 Pagi: segelas air → sarapan 5 minit → siapkan anak\n🌞 Siang: 1 tabiat sihat (air, bekal, gerak sekejap)\n🌇 Petang: jalan 10 minit\n🌙 Malam: telefon jauh dari katil, tidur 7 jam\n\nBoleh Momyizz tanya: bahagian hari mana yang paling kalut untuk [nama]?"},

{"n": 4, "tajuk": "3 perkara Momyizz belajar sejak kongsi ilmu kesihatan", "bila": "Ahad 6 Dis, 18:30",
 "platform": "TikTok · Reels · Facebook · Instagram · Threads",
 "nota": "Boleh guna gambar sebenar kelas / acara / komuniti yang Momyizz hadiri. Fokus pada ilmu, bukan ganjaran atau pendapatan.",
 "video": [
  ("0–3s", "Momyizz pegang buku nota penuh tulisan", "3 perkara Momyizz belajar sejak mula kongsi ilmu kesihatan 📒"),
  ("3–15s", "Skrin laman rasmi (KKM / NIH), Momyizz tanda nota", "1. Semak sumber dulu. Viral tak semestinya betul."),
  ("15–27s", "Pinggan makanan, botol air, kasut jalan", "2. Amalan dulu, produk kemudian. Tiada produk yang ganti makan, tidur & bergerak."),
  ("27–40s", "Gambar sebenar kelas / komuniti / [acara sebenar]", "3. Komuniti penting. Belajar sama-sama, saling ingatkan, lebih mudah konsisten."),
  ("40–45s", "Momyizz ke kamera", "Mana satu korang paling setuju? Komen 1, 2 atau 3 👇"),
 ],
 "slaid": [
  "3 PERKARA MOMYIZZ BELAJAR 📒\nSejak mula kongsi ilmu kesihatan",
  "1️⃣ SEMAK SUMBER DULU\nViral tak semestinya betul. Rujuk KKM, WHO, NIH.",
  "2️⃣ AMALAN DULU, PRODUK KEMUDIAN\nTiada produk yang ganti makan seimbang, tidur & bergerak.",
  "3️⃣ KOMUNITI PENTING\nBelajar sama-sama, saling ingatkan, lebih mudah konsisten.",
  "Mana satu korang paling setuju?\nKomen 1, 2 atau 3 👇",
  "Nak senarai semak fakta kesihatan Momyizz?\nKomen SEMAK 💛",
 ],
 "teks": "3 perkara Momyizz belajar sejak mula kongsi ilmu kesihatan 📒\n\n1️⃣ Semak sumber dulu. Viral tak semestinya betul.\n2️⃣ Amalan dulu, produk kemudian. Tiada produk yang ganti makan seimbang, tidur & bergerak.\n3️⃣ Komuniti penting. Belajar sama-sama, saling ingatkan, lebih mudah konsisten.\n\nMana satu korang paling setuju? 👇",
 "caption": "3 perkara Momyizz belajar sejak mula kongsi ilmu kesihatan 📒 Mana satu korang paling setuju? Komen 1, 2 atau 3 👇" + TAG,
 "pintu": ("SEMAK", "senarai semak fakta kesihatan sebelum percaya"),
 "dm": "Hai [nama] 😊 Terima kasih komen SEMAK! Ni senarai semak yang Momyizz guna sebelum percaya info kesihatan:\n\n✅ Siapa sumbernya? (KKM, WHO, NIH, doktor bertauliah)\n✅ Ada tarikh & rujukan kajian?\n✅ Janji 'sembuh cepat' atau 'tanpa usaha'? Hati-hati\n✅ Produk ada nombor pendaftaran yang sah?\n\nBoleh Momyizz tanya: info kesihatan jenis apa yang paling selalu buat [nama] keliru?"},

{"n": 5, "tajuk": "Ramai tanya Momyizz buat apa dari rumah", "bila": "Ahad 13 Dis, 18:30",
 "platform": "Threads · Instagram · Facebook (BUKAN TikTok)",
 "nota": "JANGAN post di TikTok (MLM 'NOT ALLOWED' dalam garis panduan TikTok). Tiada angka pendapatan, kereta, percutian atau 'bebas kewangan'. Nama syarikat & penerangan bisnes hanya dalam DM. Semak dengan upline dulu.",
 "video": [
  ("0–3s", "Momyizz di meja kerja rumah, tersenyum", "Ramai tanya: Momyizz buat apa sebenarnya dari rumah? 🤔"),
  ("3–15s", "Momyizz rakam konten, baca nota", "Momyizz kongsi ilmu kesihatan untuk keluarga, macam yang korang tengok setiap hari."),
  ("15–28s", "Momyizz balas mesej, susun produk di rak", "Dan Momyizz bantu keluarga lain dapatkan produk kesihatan yang Momyizz sendiri guna dalam rutin."),
  ("28–40s", "Gambar komuniti / kelas", "Semua ni sebahagian bisnes kecil Momyizz dari rumah, dengan sokongan komuniti yang sama-sama belajar."),
  ("40–45s", "Momyizz ke kamera", "Nak tahu lebih? Komen CERITA, Momyizz kongsi dalam DM 💛"),
 ],
 "slaid": [
  "MOMYIZZ BUAT APA DARI RUMAH? 🤔\nRamai tanya, jom Momyizz cerita",
  "1️⃣ KONGSI ILMU\nTips kesihatan keluarga setiap hari, dari sumber rasmi",
  "2️⃣ BANTU KELUARGA LAIN\nDapatkan produk kesihatan yang Momyizz sendiri guna",
  "3️⃣ BELAJAR SAMA-SAMA\nKomuniti yang saling sokong & ingatkan",
  "SEMUA INI\nBisnes kecil Momyizz dari rumah 🏡",
  "Nak tahu lebih?\nKomen CERITA, Momyizz kongsi dalam DM 💛",
 ],
 "teks": "Ramai tanya: Momyizz buat apa sebenarnya dari rumah? 🤔\n\n1️⃣ Kongsi ilmu kesihatan keluarga setiap hari\n2️⃣ Bantu keluarga lain dapatkan produk kesihatan yang Momyizz sendiri guna\n3️⃣ Belajar sama-sama dalam komuniti yang saling sokong\n\nSemua ni bisnes kecil Momyizz dari rumah. 🏡\n\nNak tahu lebih? Komen CERITA, Momyizz kongsi dalam DM 💛",
 "caption": "Ramai tanya Momyizz buat apa dari rumah 🏡 Kongsi ilmu, bantu keluarga lain, belajar sama-sama.\n\nNak tahu lebih? Komen CERITA, Momyizz kongsi dalam DM 💛" + TAG,
 "pintu": ("CERITA", "cerita bisnes kecil Momyizz dari rumah"),
 "dm": "Hai [nama] 😊 Terima kasih komen CERITA!\n\nSebelum Momyizz cerita, boleh Momyizz tanya dulu: [nama] tengah cari apa sekarang?\n\n1️⃣ Ilmu kesihatan untuk keluarga\n2️⃣ Produk yang Momyizz guna\n3️⃣ Nak tahu pasal bisnes dari rumah\n\nNanti Momyizz terangkan ikut apa yang [nama] perlukan 💛\n\n(Nota untuk Momyizz: terangkan bisnes hanya di sini, tanpa angka pendapatan; guna bahan rasmi / upline.)"},
]


# Siri Kulit & Facial Spa (Disember 2026)
PINTU.update({'Kulit kusam hujung tahun: aircond, tidur lewat & stres': ('SLOT', 'slot facial di rumah Disember + tips kulit segar', 'Kulit korang hujung tahun ni…', 'Kusam & penat 😮\u200d💨', 'Okay je 😌'),
 'Cara cuci muka yang betul: 60 saat & air suam': ('CUCI', 'langkah cuci muka 60 saat', 'Korang cuci muka biasanya…', 'Bawah 20 saat ⚡', 'Satu minit ⏱️'),
 'Di sebalik tabir: sesi facial di rumah Momyizz': ('SLOT', 'slot facial Disember yang masih kosong', "'Me time' terakhir korang…", 'Minggu ni 💛', 'Tak ingat 🙈'),
 'Toner: perlu ke tak?': ('TONER', 'cara guna toner yang betul', 'Korang guna toner?', 'Setiap hari 💧', 'Tak pernah 🙅'),
 'Susunan skincare: dari nipis ke pekat': ('SUSUN', 'susunan skincare pagi & malam', 'Rutin skincare korang…', '1–2 langkah 🧴', '5 langkah ke atas ✨'),
 'Soalan paling kerap tentang facial di rumah': ('SLOT', 'jawapan penuh + slot facial yang masih ada', 'Facial di rumah, korang lebih risau pasal…', 'Kebersihan 🧼', 'Kulit sensitif 🌸'),
 'Kulit sensitif: patch test & bila perlu jumpa doktor kulit': ('SENSITIF', 'cara patch test produk baharu', 'Kulit korang sensitif?', 'Ya, cepat pedih 🌸', 'Tak sangat 😌'),
 'Masker muka: berapa kerap & cara betul': ('MASKER', 'cara pakai masker yang betul', 'Korang pakai masker…', 'Setiap minggu 🧖\u200d♀️', 'Jarang sekali 🙈'),
 'Facial di rumah vs di spa: apa bezanya': ('SLOT', 'slot facial di rumah yang masih kosong', 'Korang lebih suka…', 'Facial di spa 🏢', 'Facial di rumah 🏡'),
 'SPF setiap hari, termasuk selepas facial': ('SPF', 'cara sapu SPF yang cukup', 'SPF dalam rumah?', 'Tetap sapu ☀️', 'Tak perlu 🏠'),
 'Hadiah hujung tahun: sesi facial untuk ibu & kawan': ('HADIAH', 'kad hadiah sesi facial', 'Hadiah hujung tahun korang lebih suka…', 'Barang 🎁', 'Pengalaman 💆\u200d♀️'),
 'Rutin kulit 5 minit malam untuk ibu sibuk': ('MALAM', 'rutin malam 3 langkah', 'Malam, korang…', 'Cuci muka dulu 🧼', 'Terus tidur 😴'),
 'Kulit dari dalam: tidur, air & pemakanan': ('GLOWING', 'pinggan glowing 5 komponen', 'Kulit korang lebih ikut…', 'Skincare 🧴', 'Makanan & tidur 🥗'),
 'Kesilapan skincare paling biasa': ('SILAP', 'senarai 7 kesilapan skincare', 'Pernah beli skincare sebab viral?', 'Pernah 🙈', 'Tak pernah ✅'),
 'Kulit untuk majlis & cuti sekolah: persediaan 7 hari': ('MAJLIS', 'pelan kulit 7 hari sebelum majlis', 'Ada majlis bulan ni?', 'Ada 🎉', 'Tiada 🙂'),
 'Azam kulit 2027 & refleksi akhir tahun': ('2027', 'senarai semak rutin kulit 2027', 'Azam 2027 korang lebih kepada…', 'Kesihatan 💚', 'Kulit & diri ✨')})
