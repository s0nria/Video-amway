# -*- coding: utf-8 -*-
"""Slot pagi Disember (DISAHKAN pengguna 30 Nov 2026): Threads & Facebook.

07:30 Sapaan pagi : kata sapaan / semangat, tanpa jualan, <= 130 aksara (boleh guna latar warna Facebook)
10:00 Kuiz pagi   : soalan pilihan jawapan; jawapannya ialah teks info 13:00 hari itu
13:00 Info        : bina.py tambah "Jawapan kuiz pagi tadi: X) ... ✅" di awal teks info sedia ada

Format: tema -> (sapaan, soalan, [pilihan A, B, (C)], huruf jawapan)
Peraturan: Momyizz & korang, tiada nama produk, tiada 'percuma/free', tiada RM.
"""

PAGI = {
 "Kulit kusam hujung tahun: aircond, tidur lewat & stres": (
  "Selamat pagi, ibu-ibu 🌿 Hujung tahun memang penat, tapi korang dah buat yang terbaik. Minum segelas air dulu, ya 💛",
  "Kenapa kulit selalu rasa ketat bila lama duduk dalam bilik beraircond?", ["Kurang tidur", "Udara aircond yang kering", "Makan pedas"], "B"),
 "Kafein & tidur": (
  "Selamat pagi 🌤️ Kopi pertama hari ni, nikmati perlahan-lahan ☕ Semoga hari korang lebih tenang dari semalam 💛",
  "Kafein yang diminum berapa jam sebelum tidur masih boleh kurangkan tidur (kajian 2013)?", ["1 jam", "3 jam", "6 jam"], "C"),
 "Cara cuci muka yang betul: 60 saat & air suam": (
  "Selamat pagi, cantik 🌸 Sebelum kejar masa, ambil 1 minit untuk diri sendiri. Korang layak dihargai 💛",
  "Air apa yang disaran pakar dermatologi untuk cuci muka?", ["Air panas", "Air suam", "Air ais"], "B"),
 "Usus: 'otak kedua' & tempat nutrien diserap": (
  "Selamat pagi 🌿 Badan korang bekerja keras setiap hari. Pagi ni, beri dia sarapan yang baik, ya 💛",
  "Di bahagian mana kebanyakan nutrien daripada makanan diserap?", ["Perut", "Usus kecil", "Usus besar"], "B"),
 "Di sebalik tabir: sesi facial di rumah Momyizz": (
  "Selamat pagi, ibu hebat 💛 Jaga semua orang setiap hari bukan kerja kecil. Hari ni, senyum untuk diri sendiri juga 🌸",
  "Sebelum guna produk kulit baharu pada muka, apa yang pakar dermatologi saran?", ["Terus sapu satu muka", "Uji dulu di kawasan kecil", "Campur dengan produk lain"], "B"),
 "Usus & otak saling berhubung": (
  "Selamat pagi 🥦 Hari baru, peluang baru untuk tambah satu sayur dalam pinggan. Sikit pun dikira! 💪",
  "WHO saran dewasa ambil sekurang-kurangnya berapa gram serat sehari?", ["10 g", "25 g", "50 g"], "B"),
 "Toner: perlu ke tak?": (
  "Selamat pagi Isnin 💧 Mula minggu dengan perlahan, satu langkah demi satu langkah. Korang mampu 💛",
  "Bila toner digunakan dalam rutin skincare?", ["Sebelum cuci muka", "Selepas cuci muka, sebelum serum", "Selepas pelindung matahari"], "B"),
 "Probiotik vs prebiotik vs makanan fermentasi": (
  "Selamat pagi 🌿 Perut yang tenang, hati pun tenang. Semoga hari ni lancar untuk korang sekeluarga 💛",
  "Betul atau salah: semua probiotik sama kesannya?", ["Betul", "Salah, kesannya bergantung pada strain"], "B"),
 "Susunan skincare: dari nipis ke pekat": (
  "Selamat pagi ✨ Tak perlu sempurna untuk mula. Cukup buat yang terbaik hari ni, esok kita sambung lagi 💛",
  "Waktu pagi, apa langkah terakhir dalam susunan skincare?", ["Toner", "Serum", "Pelindung matahari (SPF)"], "C"),
 "Sarapan untuk otak: telur, oat & bijirin": (
  "Selamat pagi 🍳 Sarapan bukan untuk anak je, untuk ibu juga. Jom duduk 5 minit & makan dulu 💛",
  "Kuning telur kaya dengan satu nutrien yang penting untuk ingatan. Apa namanya?", ["Kolin", "Kafein", "Gluten"], "A"),
 "Soalan paling kerap tentang facial di rumah": (
  "Selamat pagi Jumaat 🌸 Semoga hari ni penuh berkat & tenang. Doakan yang baik-baik untuk diri sendiri juga 💛",
  "Betul atau salah: kulit sensitif tak boleh buat penjagaan kulit langsung?", ["Betul", "Salah, boleh, tapi pilih produk teliti & uji dulu"], "B"),
 "Pemakanan usus sihat: 30 jenis tumbuhan seminggu": (
  "Selamat pagi hujung minggu 🌿 Masa yang sesuai untuk rehat, gerak sikit & makan bersama keluarga 💛",
  "Serat ialah 'makanan' utama untuk siapa dalam usus?", ["Bakteria baik", "Sel darah", "Enzim perut"], "A"),
 "Kulit sensitif: patch test & bila perlu jumpa doktor kulit": (
  "Selamat pagi Ahad 🌸 Hari ni, beri diri sendiri izin untuk berehat. Rehat pun sebahagian daripada usaha 💛",
  "AAD saran uji produk baharu di lengan bawah selama berapa hari?", ["1 hari", "7–10 hari", "30 hari"], "B"),
 "Dinding usus & 'leaky gut': fakta vs viral": (
  "Selamat pagi 🔬 Jumpa berita kesihatan viral hari ni? Tarik nafas & semak dulu. Tenang itu kuat 💛",
  "'Leaky gut syndrome' yang viral tu, dah diiktiraf sebagai diagnosis perubatan?", ["Dah", "Belum"], "B"),
 "Masker muka: berapa kerap & cara betul": (
  "Selamat pagi 🧖‍♀️ Penat semalam biar tinggal semalam. Hari ni kita mula semula dengan senyuman 💛",
  "Masker DIY viral mana yang boleh buat kulit pedih?", ["Jus lemon & ubat gigi", "Masker berlabel, ikut arahan"], "A"),
 "Makanan untuk otak: omega-3 & ikan tempatan": (
  "Selamat pagi 🐟 Menu hari ni dah fikir? Ikan kembung goreng pun dah cukup istimewa untuk keluarga 💛",
  "DHA (sejenis omega-3) ialah antara lemak utama dalam…?", ["Otak & mata", "Kuku", "Rambut"], "A"),
 "Facial di rumah vs di spa: apa bezanya": (
  "Selamat pagi, ibu-ibu 💛 Korang bukan robot. Penat itu normal, rehat itu perlu. Semoga hari ni lebih ringan 🌸",
  "Rehat untuk diri sendiri tu kemewahan atau keperluan?", ["Kemewahan", "Keperluan"], "B"),
 "Protein tumbuhan & usus: soya, tempe, kekacang": (
  "Selamat pagi 🫘 Tempe, tauhu, kekacang: protein bajet yang tetap berkhasiat. Selamat memasak hari ni 💛",
  "Tempe, tauhu & kekacang memberi protein dan…?", ["Serat", "Kafein", "Alkohol"], "A"),
 "SPF setiap hari, termasuk selepas facial": (
  "Selamat pagi Sabtu ☀️ Nak keluar bawa anak? Jangan lupa topi, air & pelindung matahari. Selamat berhujung minggu 💛",
  "Bila di luar, pelindung matahari perlu disapu semula setiap berapa jam?", ["2 jam", "6 jam", "Sekali sehari cukup"], "A"),
 "Jantung, otak & tidur: rumusan siri": (
  "Selamat pagi Ahad ❤️ Jantung sihat, hati tenang. Jom jalan 10 minit sekeluarga pagi ni 👟",
  "Berapa perkara utama untuk kesihatan jantung & otak yang disenaraikan AHA?", ["3", "5", "8"], "C"),
 "Hadiah hujung tahun: sesi facial untuk ibu & kawan": (
  "Selamat pagi 🎁 Hadiah terbaik kadang-kadang ialah masa & perhatian. Siapa korang nak hubungi hari ni? 💛",
  "Kajian awal: hadiah jenis apa yang cenderung beri kegembiraan lebih lama?", ["Barang", "Pengalaman"], "B"),
 "Flora intim wanita: bakteria baik yang jaga keseimbangan": (
  "Selamat pagi, wanita hebat 🌸 Jaga orang lain setiap hari, jangan lupa jaga diri sendiri juga. Korang penting 💛",
  "Bakteria baik utama dalam flora intim wanita yang sihat dipanggil…?", ["Lactobacillus", "E. coli", "Salmonella"], "A"),
 "Rutin kulit 5 minit malam untuk ibu sibuk": (
  "Selamat pagi 🌙 Semalam tidur lena? Kalau tak, takpe. Malam ni kita cuba tidur awal sikit, ya 💛",
  "Kenapa pakar dermatologi saran tanggal mekap sebelum tidur?", ["Mekap boleh sumbat liang pori", "Supaya mekap esok lebih cantik"], "A"),
 "Kebersihan intim: kurang produk, lebih selesa": (
  "Selamat pagi 🌸 Badan wanita sangat bijak menjaga dirinya. Hari ni, dengar badan korang & rehat bila perlu 💛",
  "Betul atau salah: douching (cucian ke dalam faraj) disarankan untuk kebersihan?", ["Betul", "Salah"], "B"),
 "Kulit dari dalam: tidur, air & pemakanan": (
  "Selamat pagi 🍊 Cuti umum hari ni? Masa yang baik untuk sarapan perlahan bersama keluarga. Nikmati hari korang 💛",
  "Vitamin C diperlukan badan untuk menghasilkan…?", ["Kolagen", "Kafein", "Gula"], "A"),
 "Kranberi: fakta vs mitos": (
  "Selamat pagi Sabtu 🍒 Baca label sebelum beli, tapi jangan lupa nikmati makanan dengan tenang juga 💛",
  "Kenapa banyak jus kranberi kotak ditambah gula?", ["Kranberi sangat masam", "Untuk warna", "Supaya tahan lama"], "A"),
 "Kesilapan skincare paling biasa": (
  "Selamat pagi Ahad 🌿 Semua orang pernah buat silap, termasuk Momyizz. Yang penting kita belajar & terus cuba 💛",
  "Kenapa pakar dermatologi saran jangan picit jerawat?", ["Boleh tinggalkan parut", "Jerawat cepat hilang"], "A"),
 "Bila wanita perlu jumpa doktor & saringan serviks": (
  "Selamat pagi 🩺 Sayang diri termasuk buat pemeriksaan kesihatan tepat pada masanya. Korang berbaloi dijaga 💛",
  "Kanser serviks boleh dikesan awal melalui ujian apa?", ["Ujian gula darah", "Pap smear & ujian HPV", "X-ray dada"], "B"),
 "Kulit untuk majlis & cuti sekolah: persediaan 7 hari": (
  "Selamat pagi 🎉 Ada majlis minggu ni? Senyuman korang aksesori paling cantik. Semoga hari ni menyeronokkan 💛",
  "Seminggu sebelum majlis, elok ke cuba produk penjagaan kulit baharu?", ["Elok, cuba banyak", "Tak, kekal dengan produk biasa"], "B"),
 "Rutin harian wanita sihat: usus, tidur, air & gerak": (
  "Selamat pagi 🌸 Esok hari terakhir 2026. Terima kasih badan, sebab bawa korang sejauh ni 💛",
  "Kesan probiotik bergantung pada apa?", ["Warna paket", "Strain probiotik", "Saiz paket"], "B"),
 "Azam kulit 2027 & refleksi akhir tahun": (
  "Selamat pagi, hari terakhir 2026 ✨ Terima kasih sudi bersama Momyizz. Semoga 2027 lebih sihat & bahagia 💛",
  "Purata berapa hari untuk tabiat baharu jadi automatik (Lally, 2010)?", ["7 hari", "21 hari", "66 hari"], "C"),
}

# 22:00 Penutup malam (DISAHKAN pengguna 30 Nov 2026): tenang, positif, bangkit bertenaga esok. Threads & Facebook + poster.
# Format: tema -> (teks penuh <= 500 aksara, ayat poster <= 90 aksara)
MALAM = {
 "Kulit kusam hujung tahun: aircond, tidur lewat & stres": (
  "Selamat malam, ibu-ibu 🌙\n\nHari ni mungkin penat, mungkin kalut. Tapi korang tetap sampai ke penghujungnya, dan itu dah cukup hebat.\n\nLetak telefon jauh sikit, tarik nafas perlahan tiga kali, dan beri badan rehat yang dia layak dapat.\n\nEsok kita mula semula, lebih segar 💛",
  "Penat hari ni tanda korang dah berusaha. Rehatlah, esok kita mula semula 💛"),
 "Kafein & tidur": (
  "Selamat malam 🌙\n\nKalau hari ni banyak sangat kopi, takpe. Esok boleh cuba kurangkan sikit lepas tengah hari.\n\nMalam ni, cuba matikan lampu terang sejam sebelum tidur dan biar fikiran perlahan-lahan reda.\n\nTidur yang lena hari ni = tenaga yang cukup esok ✨",
  "Biar fikiran reda, biar badan rehat. Esok tenaga korang lebih penuh ✨"),
 "Cara cuci muka yang betul: 60 saat & air suam": (
  "Selamat malam, cantik 🌙\n\nSebelum tidur, beri satu minit untuk diri sendiri: cuci muka perlahan, sapu pelembap, dan senyum pada cermin.\n\nBukan sebab nak sempurna, tapi sebab korang layak dijaga.\n\nTidur lena, esok kita bangun dengan wajah yang lebih segar 💛",
  "Satu minit untuk diri sendiri sebelum tidur. Korang layak dijaga 💛"),
 "Usus: 'otak kedua' & tempat nutrien diserap": (
  "Selamat malam 🌙\n\nTerima kasih pada badan yang bekerja keras hari ni, mencerna, menyerap dan membawa korang ke sana sini.\n\nMalam ni, rehatkan perut sebelum tidur, minum segelas air, dan lepaskan apa yang tak dapat diubah hari ni.\n\nEsok, kita jaga dia lebih baik lagi 🌿",
  "Terima kasih badan, sebab bekerja keras hari ni. Rehatlah 🌿"),
 "Di sebalik tabir: sesi facial di rumah Momyizz": (
  "Selamat malam, ibu hebat 🌙\n\nHari ni korang mungkin jaga ramai orang. Sekarang giliran korang untuk dijaga, walaupun hanya 10 minit.\n\nDuduk diam, minum air suam, dan ingat satu perkara baik yang korang buat hari ni.\n\nEsok, mulakan dengan rasa cukup 💛",
  "Sekarang giliran korang untuk dijaga, walaupun hanya 10 minit 💛"),
 "Usus & otak saling berhubung": (
  "Selamat malam 🌙\n\nHari ni dah makan sayur? Kalau belum cukup, takpe. Esok ada peluang baru.\n\nYang penting, korang sedar dan mahu cuba. Itu langkah pertama yang paling susah.\n\nTidur awal sikit malam ni, supaya esok badan & fikiran sama-sama segar 🌿",
  "Belum sempurna hari ni? Takpe. Esok ada peluang baru 🌿"),
 "Toner: perlu ke tak?": (
  "Selamat malam Isnin 🌙\n\nHari pertama minggu ni dah lepas. Apa pun yang berlaku, korang dah berjaya melaluinya.\n\nSenaraikan satu perkara yang korang syukuri hari ni, walaupun kecil.\n\nRehat cukup-cukup, esok kita teruskan langkah demi langkah 💛",
  "Hari pertama minggu ni dah berjaya dilalui. Bangga dengan diri sendiri 💛"),
 "Probiotik vs prebiotik vs makanan fermentasi": (
  "Selamat malam 🌙\n\nBadan yang tenang mudah tidur lena. Elak makan berat dekat waktu tidur, dan biar perut berehat.\n\nTutup hari ni dengan doa dan harapan yang baik untuk diri sendiri dan keluarga.\n\nEsok, kita bangun dengan perut ringan & hati lapang 🌿",
  "Tutup hari dengan harapan yang baik. Esok bangun dengan hati lapang 🌿"),
 "Susunan skincare: dari nipis ke pekat": (
  "Selamat malam ✨\n\nTak perlu banyak langkah untuk jaga diri. Cuci muka, lembapkan, tidur cukup. Asas yang konsisten lebih bermakna dari rutin yang sempurna.\n\nSama juga dengan hidup: satu langkah kecil setiap hari.\n\nRehatlah, esok kita sambung lagi 💛",
  "Satu langkah kecil setiap hari lebih bermakna dari sempurna sekali ✨"),
 "Sarapan untuk otak: telur, oat & bijirin": (
  "Selamat malam 🌙\n\nNak pagi esok kurang kalut? Sediakan satu benda malam ni: telur rebus dalam peti, oat dalam bekas, atau botol air di meja.\n\nPersediaan kecil malam ni, pagi esok lebih tenang.\n\nTidur lena, semoga esok penuh tenaga 🍳",
  "Persediaan kecil malam ni, pagi esok lebih tenang 🌙"),
 "Soalan paling kerap tentang facial di rumah": (
  "Selamat malam Jumaat 🌙\n\nMinggu ni dah hampir habis. Terima kasih pada diri sendiri sebab terus bertahan dan berusaha.\n\nMalam ni, tutup telefon awal sikit dan habiskan masa dengan orang tersayang.\n\nSemoga hujung minggu korang tenang & penuh rehat 💛",
  "Terima kasih pada diri sendiri sebab terus bertahan minggu ni 💛"),
 "Pemakanan usus sihat: 30 jenis tumbuhan seminggu": (
  "Selamat malam hujung minggu 🌙\n\nHari ni dah rehat secukupnya? Kalau belum, malam ni masa yang sesuai.\n\nTak perlu buat semua. Cukup buat apa yang buat hati tenang.\n\nEsok kita isi semula tenaga untuk minggu baru 🌿",
  "Tak perlu buat semua. Cukup buat apa yang buat hati tenang 🌿"),
 "Kulit sensitif: patch test & bila perlu jumpa doktor kulit": (
  "Selamat malam Ahad 🌙\n\nMinggu baru bermula esok. Bukan perlu sempurna, cukup bersedia.\n\nSediakan pakaian, beg dan bekal awal malam ni. Kemudian beri diri sendiri izin untuk tidur awal.\n\nKorang dah bersedia lebih dari yang korang sangka 💛",
  "Minggu baru bermula esok. Bukan perlu sempurna, cukup bersedia 💛"),
 "Dinding usus & 'leaky gut': fakta vs viral": (
  "Selamat malam 🔬\n\nBanyak berita menakutkan di media sosial hari ni? Tak semua perlu dibawa tidur.\n\nTutup aplikasi, tarik nafas perlahan, dan fokus pada apa yang korang boleh kawal: makan, tidur, bergerak.\n\nFikiran tenang, tidur lena, esok lebih kuat 💛",
  "Tak semua berita perlu dibawa tidur. Fokus pada apa yang boleh dikawal 💛"),
 "Masker muka: berapa kerap & cara betul": (
  "Selamat malam 🌙\n\nRehat bukan tanda lemah. Rehat ialah cara badan & minda pulih untuk esok.\n\nMalam ni, cuba 5 minit tanpa skrin sebelum tidur. Dengar nafas sendiri, rasakan badan berehat.\n\nEsok, korang bangun dengan versi diri yang lebih segar ✨",
  "Rehat bukan tanda lemah. Rehat ialah cara kita pulih untuk esok ✨"),
 "Makanan untuk otak: omega-3 & ikan tempatan": (
  "Selamat malam 🌙\n\nOtak pun perlu rehat selepas seharian berfikir, merancang dan risau tentang semua orang.\n\nTulis 3 perkara yang perlu dibuat esok, kemudian lepaskan dari fikiran. Kertas boleh ingat untuk korang.\n\nTidur lena, esok fikiran lebih jelas 🧠",
  "Tulis apa yang perlu dibuat esok, kemudian lepaskan. Tidurlah 🧠"),
 "Facial di rumah vs di spa: apa bezanya": (
  "Selamat malam, ibu-ibu 🌙\n\nKorang tak perlu jadi kuat setiap masa. Penat itu normal, menangis pun tak apa.\n\nYang penting, korang tak bersendirian. Ramai ibu di luar sana rasa perkara yang sama.\n\nRehatlah malam ni. Esok, kita bangkit semula sama-sama 💛",
  "Tak perlu kuat setiap masa. Rehatlah, esok kita bangkit sama-sama 💛"),
 "Protein tumbuhan & usus: soya, tempe, kekacang": (
  "Selamat malam 🌙\n\nHari ni dah masak, kemas, jaga keluarga. Itu bukan perkara kecil.\n\nBeri diri sendiri pujian sebelum tidur. Sebut dalam hati: 'Hari ni dah buat yang terbaik.' Momyizz pun buat setiap malam.\n\nEsok, kita teruskan dengan semangat baru 🌿",
  "Puji diri sendiri sebelum tidur: hari ni dah buat yang terbaik 🌿"),
 "SPF setiap hari, termasuk selepas facial": (
  "Selamat malam Sabtu 🌙\n\nSeronok keluar dengan keluarga hari ni? Simpan kenangan baik tu dalam hati.\n\nMalam ni, rehatkan kaki, minum air, dan tidur cukup.\n\nHujung minggu bukan untuk kejar semua, tapi untuk isi semula tenaga 💛",
  "Hujung minggu bukan untuk kejar semua, tapi untuk isi semula tenaga 💛"),
 "Jantung, otak & tidur: rumusan siri": (
  "Selamat malam Ahad 🌙\n\nTabiat sihat bukan perlombaan. Satu langkah kecil yang korang kekalkan lebih bermakna dari sepuluh yang terhenti.\n\nEsok minggu baru. Pilih satu tabiat untuk diteruskan.\n\nTidur lena, jantung tenang, esok lebih bertenaga ❤️",
  "Tabiat sihat bukan perlombaan. Satu langkah kecil yang kekal ❤️"),
 "Hadiah hujung tahun: sesi facial untuk ibu & kawan": (
  "Selamat malam 🌙\n\nSebelum tidur, hantar satu mesej kepada orang yang korang sayang: 'Terima kasih, sebab ada.'\n\nHadiah paling berharga kadang-kadang hanyalah perhatian.\n\nTidur dengan hati yang penuh, esok bangun dengan senyuman 💛",
  "Hadiah paling berharga kadang-kadang hanyalah perhatian 💛"),
 "Flora intim wanita: bakteria baik yang jaga keseimbangan": (
  "Selamat malam, wanita hebat 🌸\n\nBadan korang bijak menjaga dirinya. Tugas kita cuma beri dia rehat, air dan makanan yang baik.\n\nMalam ni, dengar badan. Kalau penat, tidur awal. Kalau risau, tulis dan lepaskan.\n\nEsok, bangun dengan rasa sayang pada diri sendiri 💛",
  "Dengar badan korang. Kalau penat, tidur awal. Esok lebih kuat 🌸"),
 "Rutin kulit 5 minit malam untuk ibu sibuk": (
  "Selamat malam 🌙\n\n5 minit sebelum tidur untuk diri sendiri: cuci muka, sapu pelembap, tutup lampu.\n\nRutin kecil ni bukan sekadar untuk kulit, tapi tanda korang hargai diri sendiri.\n\nTidur lena, esok bangun lebih segar & bersemangat ✨",
  "5 minit untuk diri sendiri sebelum tidur. Korang layak dihargai ✨"),
 "Kebersihan intim: kurang produk, lebih selesa": (
  "Selamat malam 🌸\n\nKadang-kadang kurang itu lebih: kurang risau, kurang bandingkan diri, kurang skrin sebelum tidur.\n\nMalam ni, lepaskan satu perkara yang buat korang rasa berat.\n\nEsok, mulakan dengan hati yang lebih ringan 💛",
  "Kurang risau, kurang bandingkan diri. Esok hati lebih ringan 💛"),
 "Kulit dari dalam: tidur, air & pemakanan": (
  "Selamat malam 🌙\n\nCuti umum hari ni dah dinikmati? Semoga ada masa rehat dan gelak ketawa bersama keluarga.\n\nTidur cukup malam ni ialah 'skincare' paling murah dan paling berkesan untuk badan pulih.\n\nEsok, bangun dengan tenaga yang penuh 🍊",
  "Tidur cukup ialah rehat terbaik untuk badan pulih. Selamat malam 🌙"),
 "Kranberi: fakta vs mitos": (
  "Selamat malam Sabtu 🌙\n\nTak semua yang viral itu betul, dan tak semua yang perlahan itu salah.\n\nTeruskan perjalanan sihat korang dengan tenang, ikut fakta dan ikut keselesaan badan sendiri.\n\nSemoga Ahad esok penuh rehat & bahagia 💛",
  "Teruskan perjalanan dengan tenang. Perlahan pun tetap maju 💛"),
 "Kesilapan skincare paling biasa": (
  "Selamat malam Ahad 🌙\n\nSilap itu sebahagian dari belajar. Momyizz pun banyak kali silap sebelum jumpa rutin yang sesuai.\n\nJangan marah diri sendiri. Esok cuba lagi, dengan ilmu yang lebih.\n\nMinggu terakhir 2026 bermula esok. Jom habiskan dengan baik 💛",
  "Silap itu sebahagian dari belajar. Esok cuba lagi 💛"),
 "Bila wanita perlu jumpa doktor & saringan serviks": (
  "Selamat malam 🩺\n\nMenjaga diri bukan pentingkan diri. Bila korang sihat, keluarga pun lebih bahagia.\n\nKalau ada pemeriksaan yang tertangguh, tulis dalam kalendar malam ni.\n\nTidur lena, esok kita teruskan menjaga diri 💛",
  "Menjaga diri bukan pentingkan diri. Korang penting 💛"),
 "Kulit untuk majlis & cuti sekolah: persediaan 7 hari": (
  "Selamat malam 🎉\n\nHujung tahun memang penuh majlis dan jemputan. Seronok, tapi penat juga.\n\nMalam ni, rehatkan kaki dan minda. Senyuman korang esok lebih cantik bila badan cukup rehat.\n\nTidur lena, semoga esok menyeronokkan 💛",
  "Senyuman paling cantik datang dari badan yang cukup rehat 💛"),
 "Rutin harian wanita sihat: usus, tidur, air & gerak": (
  "Selamat malam 🌸\n\nEsok hari terakhir 2026. Apa satu perkara yang korang bangga capai tahun ni?\n\nKecil pun tak apa: lebih kerap minum air, tidur lebih awal, atau lebih sayang diri sendiri.\n\nTidur lena, esok kita tutup tahun dengan senyuman 💛",
  "Apa satu perkara yang korang bangga capai tahun ni? 🌸"),
 "Azam kulit 2027 & refleksi akhir tahun": (
  "Selamat malam terakhir 2026 ✨\n\nTerima kasih sebab sudi belajar, mencuba dan bertahan bersama Momyizz sepanjang tahun ni.\n\nBawa satu tabiat baik ke 2027. Lepaskan yang memberatkan di 2026.\n\nSemoga tahun baru lebih sihat, tenang & bahagia untuk korang sekeluarga 💛",
  "Bawa satu tabiat baik ke 2027. Lepaskan yang memberatkan ✨"),
}
