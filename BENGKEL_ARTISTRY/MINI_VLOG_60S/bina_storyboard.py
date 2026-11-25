"""Jana storyboard HTML (gambar dibenam base64) untuk mini vlog 60 s bengkel."""
import base64, glob, io, sys
from PIL import Image, ImageFilter

REPO = "/home/user/Video-amway"
G = REPO + "/BENGKEL_ARTISTRY/MENTAH/gambar"
ST = REPO + "/AMWAY_BRAND/STICKERS"
OUT = REPO + "/BENGKEL_ARTISTRY/MINI_VLOG_60S/storyboard.html"

def img(n, w=640, blur=0, blur_box=None):
    im = Image.open(glob.glob(f"{G}/{n:02d}-*")[0]).convert("RGB")
    im.thumbnail((w, w))
    if blur_box:  # (x0,y0,x1,y1) dalam pecahan
        W, H = im.size
        b = tuple(int(v * s) for v, s in zip(blur_box, (W, H, W, H)))
        im.paste(im.crop(b).filter(ImageFilter.GaussianBlur(14)), b[:2])
    if blur:
        im = im.filter(ImageFilter.GaussianBlur(blur))
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=72)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()

def stk(name, w=260):
    im = Image.open(f"{ST}/{name}.png"); im.thumbnail((w, w))
    buf = io.BytesIO(); im.save(buf, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()

TAG = '<div class="tag">@empayarbiz_momyizz</div>'

def phone(inner, bg=None, pos="center", cls=""):
    style = f"background-image:url({bg});background-position:{pos}" if bg else ""
    return f'<div class="phone {cls}" style="{style}">{inner}{TAG}<div class="safe"></div></div>'

def counter(num, title, bgn, sticker):
    return phone(f'''<div class="dim"></div>
      <div class="ctr"><div class="ctr-k">PELAJARAN</div><div class="ctr-n">{num}</div>
      <div class="ctr-t">{title}</div></div>
      <img class="stk stk-bl" src="{sticker}">''', img(bgn, blur=10))

S_ATAS = stk("03-satin-tunjuk-atas")
S_THUMB = stk("08-satin-thumbs-up")

scenes = [
 dict(t="0–3 s", b="HOOK", c="hook",
  mock=phone('''<div class="grad"></div><div class="hook">2 hari belajar.<br><span class="big">3</span> benda ni<br>paling melekat 🦋</div>''',
             img(75), "center 30%"),
  foto="75 · selfie Hari 1 depan pentas, melambai",
  gerak="Zoom-in perlahan 100%→108%. Teks muncul satu baris demi satu (pop 0.3 s). Angka “3” besar berdenyut sekali. Rama-rama kecil terbang masuk dari kiri.",
  vo="Dua hari dalam bengkel ni… tiga benda ni paling melekat.",
  sfx="whoosh lembut + pop pada “3”"),
 dict(t="3–9 s", b="CERITA", c="cerita",
  mock=phone('''<div class="strip">
      <img src="%s"><img src="%s"><img src="%s"><img src="%s"><img src="%s"></div>
      <div class="cap">Bengkel Transformasi<br>Perniagaan Kecantikan</div>
      <div class="chip">Hari 1 &amp; Hari 2</div>''' % (img(74,360), img(21,360), img(34,360), img(92,360), img(39,360)),
      cls="lav"),
  foto="74 skrin tajuk → 21 Modul 3 → 34 agenda spa → 92 minum pagi → 39 apron & borang konsultasi",
  gerak="Montaj potong ikut rentak muzik, ~1.2 s setiap gambar, peralihan whip-pan. Tajuk bengkel dalam kad Kertas di tengah, cip “Hari 1 & Hari 2” muncul di bawah.",
  vo="Bengkel transformasi perniagaan kecantikan. Pagi sampai petang, penuh ilmu, penuh semangat.",
  sfx="whoosh setiap potongan (perlahan)"),
 dict(t="9–12 s", b="PELAJARAN 1", c="fakta",
  mock=counter("01", "Kenal undertone", 25, S_ATAS),
  foto="25 (dikaburkan sebagai latar)",
  gerak="Kad nombor: angka 01 ‘flip’ masuk. Sticker satin tunjuk atas menghala ke angka.",
  vo="Satu: kenal undertone.", sfx="ding"),
 dict(t="12–22 s", b="PELAJARAN 1", c="fakta",
  mock=phone('''<div class="card2">
      <div class="row"><b>OVERTONE</b><span>warna di permukaan<br><i>boleh berubah</i></span></div>
      <div class="row"><b>UNDERTONE</b><span>rona dasar kulit<br><i>kekal</i></span></div>
      <div class="sw"><div style="background:#E9D98A">cool</div><div style="background:#F2A13A">warm</div>
      <div style="background:#2F54E8;color:#fff">cool</div><div style="background:#2C46A8;color:#fff">warm</div></div>
      <div class="chips"><span>warm</span><span>cool</span><span>neutral</span></div></div>''', img(26, blur=6), cls="soft"),
  foto="25 overtone & undertone → 26 carta warna kulit → 30 panduan 4 musim (Ken Burns perlahan, 2–3 s setiap satu, di belakang kad)",
  gerak="Kad Kertas: baris OVERTONE masuk dulu, kemudian UNDERTONE. Empat petak warna (dari slaid 23) ‘pop’ satu demi satu. Akhir: cip warm · cool · neutral.",
  vo="Overtone tu warna di permukaan kulit, boleh berubah sebab matahari, penjagaan kulit atau solekan. Undertone pula rona dasar yang kekal: warm, cool atau neutral. Sebab tu warna yang sama boleh nampak lain pada orang lain.",
  sfx="pop kecil pada setiap petak warna"),
 dict(t="22–25 s", b="PELAJARAN 2", c="fakta",
  mock=counter("02", "Kening 3 titik", 72, S_ATAS),
  foto="72 (dikaburkan sebagai latar)", gerak="Sama seperti kad 01.",
  vo="Dua: kening ada tiga titik.", sfx="ding"),
 dict(t="25–36 s", b="PELAJARAN 2", c="fakta",
  mock=phone('''<div class="card2 brow">
      <svg viewBox="0 0 300 150"><path d="M30 95 Q120 35 200 45 T280 80" fill="none" stroke="#6B4F3A" stroke-width="14" stroke-linecap="round"/>
      <line x1="45" y1="92" x2="45" y2="145" stroke="#9A86C8" stroke-dasharray="5 5" stroke-width="3"/>
      <line x1="200" y1="45" x2="200" y2="145" stroke="#9A86C8" stroke-dasharray="5 5" stroke-width="3"/>
      <line x1="150" y1="145" x2="278" y2="80" stroke="#9A86C8" stroke-dasharray="5 5" stroke-width="3"/>
      <circle cx="45" cy="92" r="11" fill="#E0567A"/><circle cx="200" cy="45" r="11" fill="#E0567A"/><circle cx="278" cy="80" r="11" fill="#E0567A"/>
      <text x="38" y="80" font-size="20" fill="#fff" font-weight="700">A</text></svg>
      <div class="abc"><p><b>A</b> Permulaan · lembut &amp; semula jadi</p><p><b>B</b> Puncak · ikut lengkung asal</p><p><b>C</b> Hujung · runcing, kemas</p></div></div>''',
      img(72, blur=5), cls="soft"),
  foto="72 slaid Bentuk Kening (2 s) → grafik → 57 selfie di dewan penilaian praktikal (2 s, penutup babak)",
  gerak="Grafik kening dilukis (garis ‘draw-on’ 0.8 s). Titik A, B, C muncul berturutan dengan garis putus-putus. Teks label A/B/C masuk dari kanan, satu demi satu.",
  vo="Permulaan, kekal lembut dan semula jadi. Puncak, ikut lengkung asal. Hujung, runcingkan supaya kemas.",
  sfx="‘tik’ kecil setiap titik"),
 dict(t="36–39 s", b="PELAJARAN 3", c="fakta",
  mock=counter("03", "Layan tanpa tekanan", 97, S_ATAS),
  foto="97 (dikaburkan sebagai latar)", gerak="Sama seperti kad 01.",
  vo="Tiga, dan yang ni paling Momyizz pegang.", sfx="ding"),
 dict(t="39–50 s", b="PELAJARAN 3", c="fakta",
  mock=phone('''<div class="checks"><p>✓ Tanya &amp; dengar dulu</p><p>✓ Beri ruang buat keputusan</p><p>✓ Tiada tekanan, tiada janji hasil</p></div>''',
             img(96), "center 40%"),
  foto="96 selfie di dewan (sesi Janji Khidmat) → 97 slaid Janji Khidmat → 98 slaid Langkah 5–7",
  gerak="Tiga baris senarai semak masuk satu demi satu; tanda ✓ dilukis dengan warna lavender. Latar bertukar gambar setiap ~3.5 s (cross-fade).",
  vo="Tanya dan dengar dulu sebelum cadang apa-apa. Beri ruang pelanggan buat keputusan, tanpa tekanan. Dan jangan sekali-kali janji hasil.",
  sfx="‘tick’ lembut setiap baris"),
 dict(t="50–55 s", b="RAIKAN", c="tutup",
  mock=phone('''<div class="pola p1"><img src="%s"></div><div class="pola p2"><img src="%s"></div>
      <div class="pola p3"><img src="%s"></div><div class="hand">Penat? Ya.<br>Berbaloi? Sangat. 💜</div>''' % (img(44,420), img(47,420), img(42,420,blur_box=(0.40,0.55,0.62,0.78))),
      cls="lav"),
  foto="43 → 44 → 45 → 46 → 47 photobooth (0.5 s setiap pose, kesan ‘flash’ putih) → 42 selfie sijil (NAMA DIKABURKAN)",
  gerak="Setiap pose jatuh sebagai kad polaroid yang bertindih, sedikit senget. Gambar sijil masuk terakhir dengan rama-rama & confetti lembut. Nota tangan Caveat.",
  vo="Penat? Ya. Berbaloi? Sangat.", sfx="bunyi shutter kamera setiap pose"),
 dict(t="55–60 s", b="PENUTUP + CTA", c="tutup",
  mock=phone('''<div class="q">Nak Momyizz kongsi<br>yang mana dulu?<br><span>Komen 1, 2 atau 3 👇</span></div>
      <div class="cta">Nak dapatkan produk? Klik LINK di Bio</div>
      <div class="pen">Perkongsian ilmu umum. Bukan nasihat perubatan.</div>
      <img class="stk stk-br" src="%s">''' % S_THUMB, img(76), "center 30%"),
  foto="76 selfie Hari 1 melambai (pasangan kepada hook, jadi video ‘berpusing’ semula)",
  gerak="Soalan pop masuk. CTA dalam kotak Kertas bersempadan Sage gelap. Penafian kecil kekal 5 s. Sticker satin thumbs-up di kanan bawah (dalam safe zone, tak tutup muka).",
  vo="Korang nak Momyizz kongsi yang mana dulu? Komen satu, dua atau tiga!", sfx="pop + ‘ding’ akhir"),
]

cards = "\n".join(f'''<section class="scene b-{s['c']}">
  <div class="mock">{s['mock']}</div>
  <div class="info"><div class="hd"><span class="time">{s['t']}</span><span class="beat">{s['b']}</span><span class="no">Babak {i}</span></div>
  <dl><dt>Gambar</dt><dd>{s['foto']}</dd><dt>Gerakan / grafik</dt><dd>{s['gerak']}</dd>
  <dt>Voiceover</dt><dd class="vo">“{s['vo']}”</dd><dt>SFX</dt><dd>{s['sfx']}</dd></dl></div></section>'''
  for i, s in enumerate(scenes, 1))

html = open(sys.argv[1]).read().replace("{{CARDS}}", cards)
open(OUT, "w").write(html)
print(OUT, len(html)//1024, "KB")
