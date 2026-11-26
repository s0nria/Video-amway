"""Jana preview.html: slaid carousel (dibenam) + caption dengan butang Salin + checklist."""
import base64, io, json, os
from PIL import Image
D = os.path.dirname(os.path.abspath(__file__))
def load(fmt, box):
    out = []
    for i in range(1, 8):
        im = Image.open(f"{D}/slaid_{fmt}/kening_{fmt}_{i}.png").convert("RGB"); im.thumbnail(box)
        b = io.BytesIO(); im.save(b, "JPEG", quality=80); out.append("data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode())
    return out
imgs = {"ig": load("ig", (640, 800)), "tiktok": load("tiktok", (450, 800))}
CAPS = [
 {"p": "Instagram", "max": 2200, "t": """Kening cantik cuma perlu 3 titik ✍️

Selalu rasa kening kiri kanan tak sama, atau depan kening nampak macam "dilukis"? Momyizz pun pernah! Ni nota dari bengkel solekan hari tu:

1️⃣ Permulaan (A): kekalkan bahagian depan lembut dan semula jadi
2️⃣ Puncak (B): titik tertinggi lengkungan, ikut bentuk kening asal
3️⃣ Hujung (C): bentukkan secara menirus supaya kemas

🎨 Warna pensel ikut ton kulit:
• Ton sejuk (merah jambu / kemerahan) → perang lebih cerah
• Ton hangat (keemasan / kekuningan) → perang lebih dalam
• Ton neutral → boleh cuba salah satu

Yang Momyizz pakai sekarang: pensel 2 dalam 1 (pensel + gel berwarna), kalis air, tak comot, tak berpindah 💜

💡 Tip: Bentuk → Isi → Tetapkan. Lukis halus, jangan tekan kuat di depan.

Save post ni untuk solek esok pagi 📌 Tag kawan yang selalu "kening tak sama" 😆
Tak pasti ton kulit sendiri? Komen "TON" 👇

Perkongsian ilmu umum. Bukan nasihat perubatan.
Nak dapatkan produk? Klik LINK di Bio

#Momyizz #TipsKening #TipsSolekan #Undertone #CantikSimple
@empayarbiz_momyizz"""},
 {"p": "Threads", "max": 500, "t": """Korang lukis kening ikut rasa je, atau ada teknik? 🤔

Momyizz baru belajar, rupanya cuma 3 titik:
A. Permulaan: lembut, semula jadi
B. Puncak: ikut lengkung asal
C. Hujung: menirus, kemas

Warna pensel pula ikut ton kulit: ton sejuk → perang lebih cerah, ton hangat → perang lebih dalam.

Titik mana yang paling susah untuk korang? A, B atau C?

#TipsSolekan"""},
 {"p": "Facebook", "max": 63000, "t": """Kening cantik cuma perlu 3 titik ✍️

Dalam bengkel solekan hari tu, Momyizz belajar cara bentuk kening yang lebih kemas:

A. Permulaan: kekalkan bahagian depan lembut dan semula jadi
B. Puncak: titik tertinggi lengkungan, ikut bentuk kening asal
C. Hujung: bentukkan secara menirus untuk hasil kemas

Warna pensel kening pula ikut ton kulit:
• Ton sejuk (tona merah jambu / kemerahan): perang lebih cerah, gaya lembut
• Ton hangat (tona keemasan / kekuningan): perang lebih dalam, lebih jelas
• Ton neutral: boleh cuba salah satu

Momyizz suka pensel 2 dalam 1 (pensel + gel berwarna): kalis air, tak comot dan tak berpindah, jadi kening kekal kemas sepanjang hari.

Urutannya senang: Bentuk → Isi → Tetapkan.

Korang selalu susah di titik mana? Komen A, B atau C 👇

Perkongsian ilmu umum. Bukan nasihat perubatan.
Nak dapatkan produk? Klik LINK di Bio

#Momyizz #TipsKening"""},
 {"p": "TikTok", "max": 4000, "t": """Kening cantik cuma perlu 3 titik ✍️ A permulaan, B puncak, C hujung + warna pensel ikut ton kulit. Save untuk solek esok pagi! Titik mana paling susah untuk korang: A, B atau C? 👇
Perkongsian ilmu umum. Bukan nasihat perubatan. Nak dapatkan produk? Klik LINK di Bio
#Momyizz #TipsKening #TipsSolekan #Undertone #fyp"""},
 {"p": "Komen pin", "max": 500, "t": """Komen "TON" kalau nak Momyizz kongsi cara mudah semak ton kulit sendiri (sejuk, hangat atau neutral) 💜"""},
]
LIST = {"Sebelum post": ["Semak ejaan setiap slaid", "Tag @empayarbiz_momyizz ada di setiap slaid", "Simpan 7 PNG ikut susunan (kening_1 → kening_7)"],
        "Instagram": ["Guna set IG (4:5), post sebagai carousel, jangan crop", "Tampal caption IG", "Tambah alt text + lokasi", "Lagu (pilihan) & share ke Story"],
        "TikTok": ["Guna set TikTok (9:16), pilih Photo / carousel", "Tampal caption TikTok, tambah lagu", "Semak teks tak ditutup butang TikTok"],
        "Threads / Facebook": ["Threads: upload slaid + caption Threads, topik TipsSolekan", "Facebook: upload album + caption FB"],
        "Lepas post": ["Pin komen", "Balas komen dalam 1 jam pertama", "Semak save & share selepas 24 jam"]}
html = open(f"{D}/preview_template.html").read()
html = html.replace("__IMGS__", json.dumps(imgs)).replace("__CAPS__", json.dumps(CAPS, ensure_ascii=False)).replace("__LIST__", json.dumps(LIST, ensure_ascii=False))
open(f"{D}/preview.html", "w").write(html); print(len(html)//1024, "KB")
