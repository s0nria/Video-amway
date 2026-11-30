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
