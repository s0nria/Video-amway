#!/usr/bin/env python3
"""Bina kalendar penulisan: semak had aksara, jana Markdown, masukkan data ke worksheet.

Guna:  python3 KALENDAR_PENULISAN/bina.py
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from kalendar_data import DAYS, JENIS_TEKS, PRODUK, MG_FULL, MG_PLAN, MG_INFO, MULA, BULAN, ASAL_KE_HARI  # noqa: E402
from masalah_data import MASALAH, CARA_BETUL, SUMBER, MASALAH_KUNCI  # noqa: E402
import datetime  # noqa: E402
BLN_PENDEK = ["Jan", "Feb", "Mac", "Apr", "Mei", "Jun", "Jul", "Ogo", "Sep", "Okt", "Nov", "Dis"]


def tarikh_hari(n):
    t = datetime.date.fromisoformat(MULA) + datetime.timedelta(days=n - 1)
    return f"{t.day} {BLN_PENDEK[t.month - 1]}"


def bulan_hari(n):
    for nama, a, b in BULAN:
        if a <= n <= b:
            return nama, n - a + 1
    raise SystemExit(f"Hari {n} di luar BULAN")
from soalan_data import JENIS_SOALAN, GILIR_AWAM, SOALAN_AWAM, SKRIP, PADANAN_WA  # noqa: E402
from fb_pendek_data import FB_PENDEK, HAD_FB  # noqa: E402
from threads_data import THREADS as _TH_HARI, THREADS_KUNCI, CHIPS, GAMBAR_PRODUK  # noqa: E402
# Threads: Hari 1-19 ikut nombor hari, Hari 20+ ikut kunci kalendar
THREADS = dict(_TH_HARI)
for _d in DAYS:
    if _d["d"] >= 20 and _d.get("kunci") in THREADS_KUNCI:
        THREADS[_d["d"]] = THREADS_KUNCI[_d["kunci"]]
from pintu_data import PINTU, TANPA_PRODUK, BIO, KENALKAN, CERITA  # noqa: E402
from pagi_data import PAGI, MALAM, FB_PAGI  # noqa: E402
from hijri_data import HIJRI  # noqa: E402
from carian_data import CARIAN  # noqa: E402
from promo_data import PROMO, NOTA as PROMO_NOTA, LAIN as PROMO_LAIN  # noqa: E402
HARI_MINGGU = ["Isnin", "Selasa", "Rabu", "Khamis", "Jumaat", "Sabtu", "Ahad"]
EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF\u2B50\u2764]")


def poster_path(jenis, d, suf=""):
    rel = f"poster/{jenis}-{d - 19:02d}{suf}.jpg"
    return rel if os.path.exists(os.path.join(ROOT, rel)) else None


def poster_data(days):
    out = {}
    for day in days:
        if day["d"] < 20 or day["tema"] not in PAGI:
            continue
        n = day["d"] - 19
        t = datetime.date.fromisoformat(MULA) + datetime.timedelta(days=day["d"] - 1)
        label = f"{HARI_MINGGU[t.weekday()]} · {t.day} {BLN_PENDEK[t.month - 1]}"
        esok = t + datetime.timedelta(days=1)
        hj_pagi = HIJRI[(t.year, t.month, t.day)]
        hj_malam = "Malam " + HIJRI[(esok.year, esok.month, esok.day)]  # selepas Maghrib hari Hijrah berganti
        isi = PAGI[day["tema"]][0]  # ayat penuh, tanpa 'selamat pagi' (permintaan pengguna 30 Nov 2026)
        img = (n - 1) % 6 + 1  # latar CC0 berefek (VIDEO_3D/latar, latar_efek.py)
        pos_p = {1: "bawah", 2: "bawah", 3: "atas", 4: "atas", 5: "bawah", 6: "bawah"}[img]  # elak tutup subjek gambar
        # versi 1:1 (Instagram): (kedudukan kad, potongan gambar menegak %)
        sq_p = {1: ("atas", 30), 2: ("bawah", 10), 3: ("atas", 85), 4: ("atas", 85), 5: ("bawah", 10), 6: ("bawah", 10)}[img]
        sq_m = {1: ("bawah", 90), 5: ("atas", 90)}.get(img, ("bawah", 10))
        # versi 9:16 (TikTok): (kedudukan kad, potongan gambar mendatar %)
        vt_p = {1: ("atas", 50), 3: ("atas", 50), 4: ("atas", 50)}.get(img, ("bawah", 50))
        vt_m = {1: ("atas", 20)}.get(img, ("bawah", 50))
        out[f"pagi-{n:02d}"] = {"jenis": "pagi", "v": n % 4, "img": f"pagi-{img}", "hijri": hj_pagi, "pos": pos_p, "pos_sq": sq_p[0], "crop_sq": sq_p[1], "pos_vt": vt_p[0], "cropx_vt": vt_p[1], "label": label, "tajuk": "", "teks": isi}
        out[f"malam-{n:02d}"] = {"jenis": "malam", "v": n % 4, "img": f"malam-{img}", "hijri": hj_malam, "pos": "bawah", "pos_sq": sq_m[0], "crop_sq": sq_m[1], "pos_vt": vt_m[0], "cropx_vt": vt_m[1], "label": label, "tajuk": "", "teks": MALAM[day["tema"]][1]}
    open(os.path.join(ROOT, "VIDEO_3D", "poster_data.js"), "w", encoding="utf-8").write(
        "window.POSTER=" + json.dumps(out, ensure_ascii=False) + ";\n")
    return out
HURUF = "ABC"


def kuiz_teks(soalan, pilihan):
    return (f"Kuiz pagi 🤔 {soalan}\n\n" + "\n".join(f"{HURUF[i]}) {o}" for i, o in enumerate(pilihan))
            + "\n\nKomen jawapan korang 👇 Jawapan pukul 1 petang!")


def jawapan_awal(pilihan, huruf):
    return f"Jawapan kuiz pagi tadi: {huruf}) {pilihan[HURUF.index(huruf)]} ✅\n\n"
HARI_PINTU = 15  # Hari 1-14 sudah dipost


def soalan_keadaan(pk):
    s = SKRIP.get(pk)
    if not s:
        return "[nama] paling nak tahu apa pasal topik ni?"
    return next(m[0] for k, _, m in s["langkah"] if k == "keadaan")


def pintu_json(day, tips):
    if day["d"] < HARI_PINTU or day["tema"] not in PINTU:
        return None
    kata, bahan, soalan, a, b = PINTU[day["tema"]]
    topik = day["tema"].split(":")[0]
    tanya = ("Boleh Momyizz tanya sikit: [nama] paling nak tahu apa pasal topik ni?" if day["tema"] in TANPA_PRODUK
             else "Boleh Momyizz tanya sikit: " + soalan_keadaan(day["produk"][0]))
    return {
        "kata": kata, "bahan": bahan, "soalan": soalan, "a": a, "b": b,
        "baris": f"Nak {bahan}? Komen {kata}, Momyizz DM 💛",
        "akhir": f"{soalan} Komen 1 untuk {a}, 2 untuk {b} 👇",
        "pin": f"📌 Nak {bahan}? Komen {kata}, Momyizz balas 💛\n{soalan} 1️⃣ {a} · 2️⃣ {b}",
        "stories": [f"POLL: {soalan}\nPilihan: {a} / {b}",
                    f"DI SEBALIK TABIR: rakam 5–10 saat rutin Momyizz berkaitan '{topik}'. Produk boleh kelihatan, nama tak disebut.",
                    f"KOTAK SOALAN: Tanya Momyizz apa-apa pasal {topik.lower()} 👇"],
        "dm": f"Hai [nama] 😊 Terima kasih komen {kata}! Ni {bahan} yang Momyizz janji:\n\n{tips}\n\n{tanya}",
    }
REPO_URL = "https://github.com/s0nria/Video-amway/blob/main/"


def threads_json(day):
    if day["d"] not in THREADS:
        return None
    hook, rakam, gambar, ti = THREADS[day["d"]]
    pk = day["produk"][0]
    vid = f"VIDEO_3D/threads/hari{day['d']:02d}.mp4"
    pos = f"VIDEO_3D/threads/hari{day['d']:02d}.jpg"
    return {"hook": hook, "rakam": rakam, "gambar": gambar, "teks": ti, "chips": CHIPS[pk],
            "video": os.path.exists(os.path.join(ROOT, vid)),  # MP4 diabaikan .gitignore: dihantar dalam chat
            "poster": REPO_URL + pos if os.path.exists(os.path.join(ROOT, pos)) else None}


def tulis_threads10():
    out = {}
    for day in DAYS:
        if day["d"] in THREADS and day["produk"][0] in GAMBAR_PRODUK:
            pk = day["produk"][0]
            out[str(day["d"])] = {"hook": THREADS[day["d"]][0], "chips": CHIPS[pk], "img": GAMBAR_PRODUK[pk]}
    open(os.path.join(ROOT, "VIDEO_3D", "threads10_data.js"), "w", encoding="utf-8").write(
        "window.T10=" + json.dumps(out, ensure_ascii=False) + ";\n")
FB_INDEKS = (0, 1, 3)  # 13:00, 15:00, 21:00


def panjang_fb(t):
    return len(t.encode("utf-16-le")) // 2


def skrip_untuk(teks):
    t = (teks or "").lower()
    for kata, kunci in PADANAN_WA:
        if kata in t:
            return kunci
    return None


def soalan_json():
    sk = {}
    for k, s in SKRIP.items():
        pr = PRODUK.get(s["produk"]) if s["produk"] else None
        sk[k] = {"tajuk": s["tajuk"], "amalan": s["amalan"], "doktor": s["doktor"],
                 "produk": {"nama": pr[0], "ks": pr[2]} if pr else None,
                 "langkah": [{"kod": kod, "tajuk": tj, "mesej": m} for kod, tj, m in s["langkah"]]}
    return {"jenis": {k: list(v) for k, v in JENIS_SOALAN.items()}, "skrip": sk}


def md_skrip():
    L = ["# Skrip Soalan Prospek (WhatsApp / DM / group tertutup)", "",
         "> \"Sales bukan tentang bercakap banyak. Sales ialah tentang bertanya soalan yang betul.\"", "",
         "Aliran: sapa → keadaan → impian → halangan → emosi → kesan (lembut) → ringkaskan semula → cadangan (amalan dulu, produk kemudian) → komitmen → susulan.",
         "Gantikan [nama] dengan nama prospek. Dalam worksheet: tab **Tulis** → **Skrip prospek** untuk butang salin.", "",
         "## 6 jenis soalan", "", "| # | Jenis | Tujuan |", "|---|---|---|"]
    L += [f"| {n} | {nm} | {tj} |" for n, nm, tj in JENIS_SOALAN.values()]
    L += ["", "Post awam: utamakan jenis 1–4; jenis 5 versi lembut & komitmen kecil tanpa jualan dibenarkan. Komitmen membeli & cadangan produk: ruang tertutup sahaja.", ""]
    for k, s in SKRIP.items():
        pr = PRODUK.get(s["produk"]) if s["produk"] else None
        L += [f"## {s['tajuk']}", ""]
        if s["doktor"]:
            L += [f"> ⚠️ {s['doktor']}", ""]
        for kod, tj, mesej in s["langkah"]:
            L += [f"**{tj}**", ""]
            for m in mesej:
                m = m.replace("[amalan]", s["amalan"].rstrip(".")).replace("[produk]", pr[0] if pr else "(tiada produk)")
                L += [f"- {m}"]
            L += [""]
        if pr:
            L += [f"Key selling (dari `AMWAY_BRAND/KEY_SELLING.md`): {pr[2]}", "", "Harga: maklumkan terus kepada prospek; jangan tulis RM atau perkataan percuma / free dalam mesej.", ""]
    return "\n".join(L)

LIMIT_TH, LIMIT_IG, LIMIT_SLAID = 500, 2200, 260
BANNED = re.compile(r"(?<![A-Za-z])(aku|kau|saya|awak|anda)(?![A-Za-z])", re.I)


def _strings(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for v in obj.values():
            yield from _strings(v)
    elif isinstance(obj, (list, tuple)):
        for v in obj:
            yield from _strings(v)


def check():
    errs = []
    nama_produk = re.compile(r"bodykey|nutrilite|artistry|espring|amway|dish drops", re.I)
    for n, (hook, rakam, gambar, ti) in THREADS.items():
        day = next((d for d in DAYS if d["d"] == n), None)
        if not day:
            errs.append(f"THREADS: hari {n} tiada")
            continue
        if day["produk"][0] not in CHIPS:
            errs.append(f"THREADS hari {n}: produk '{day['produk'][0]}' tiada dalam CHIPS")
        if nama_produk.search(hook) or BANNED.search(hook):
            errs.append(f"THREADS hari {n}: hook tidak boleh ada nama produk / kata ganti dilarang")
        if len(hook) > 40:
            errs.append(f"THREADS hari {n}: hook terlalu panjang ({len(hook)} > 40)")
        if ti not in (0, 1, 2, 3):
            errs.append(f"THREADS hari {n}: indeks teks tidak sah")
    for pk, chips in CHIPS.items():
        for c in chips:
            if nama_produk.search(c) or len(c) > 28:
                errs.append(f"CHIPS {pk}: '{c}' ada nama produk atau terlalu panjang")
    for tema, teks3 in FB_PENDEK.items():
        if len(teks3) != 3:
            errs.append(f"FB_PENDEK '{tema}': perlu 3 teks")
        for t in teks3:
            if panjang_fb(t) > HAD_FB:
                errs.append(f"FB_PENDEK '{tema}': {panjang_fb(t)} aksara (> {HAD_FB}): {t[:40]}")
            if BANNED.search(t):
                errs.append(f"FB_PENDEK '{tema}': kata ganti nama dilarang")
    for day in DAYS:
        if "video" in day and not carousel_tips(day["teks"][2])["cukup"]:
            errs.append(f"Hari {day['d']}: teks tips 17:30 perlu sekurang-kurangnya 2 baris ✅ / 1️⃣ untuk carousel tips")
    for tema, (jenis, teks) in SOALAN_AWAM.items():
        if jenis not in JENIS_SOALAN:
            errs.append(f"SOALAN_AWAM '{tema}': jenis '{jenis}' tidak sah")
        if jenis in ("kesan", "komitmen") and teks and ("RM" in teks or "order" in teks.lower()):
            errs.append(f"SOALAN_AWAM '{tema}': post awam tidak boleh ada harga / order")
        if teks and len(teks) > LIMIT_TH:
            errs.append(f"SOALAN_AWAM '{tema}': {len(teks)} aksara (> {LIMIT_TH})")
        if teks and BANNED.search(teks):
            errs.append(f"SOALAN_AWAM '{tema}': kata ganti nama dilarang")
    for k, s in SKRIP.items():
        if s["produk"] and s["produk"] not in PRODUK:
            errs.append(f"SKRIP {k}: produk '{s['produk']}' tiada dalam PRODUK")
        for _, _, mesej in s["langkah"]:
            for m in mesej:
                if BANNED.search(m):
                    errs.append(f"SKRIP {k}: kata ganti nama dilarang dalam '{m[:40]}'")
    for tema, (kata, bahan, soalan, a, b) in PINTU.items():
        if not re.fullmatch(r"[A-Z0-9]+", kata):
            errs.append(f"PINTU '{tema}': kata kunci '{kata}' mesti satu perkataan huruf besar")
        for t in (bahan, soalan, a, b):
            if BANNED.search(t) or re.search(r"bodykey|nutrilite|artistry|espring|amway", t, re.I):
                errs.append(f"PINTU '{tema}': kata ganti dilarang / nama produk: '{t}'")
    for c in CARIAN:
        awam = [c["hook"], c["caption"], c["tajuk"]] + [b[2] for b in c["babak"]]
        for t in awam:
            if BANNED.search(t) or re.search(r"bodykey|nutrilite|artistry|espring|amway", t, re.I):
                errs.append(f"CARIAN part {c['part']}: kata ganti dilarang / nama produk dalam teks awam: '{t[:40]}'")
        if len(c["caption"]) > LIMIT_IG or not 1 <= c["dis"] <= 31:
            errs.append(f"CARIAN part {c['part']}: caption terlalu panjang / tarikh tidak sah")
    for tema, (kfb, jfb) in FB_PAGI.items():
        for t in (kfb, jfb):
            if panjang_fb(t) > HAD_FB:
                errs.append(f"FB_PAGI '{tema}': {panjang_fb(t)} aksara (> {HAD_FB}): {t[:40]}")
            if BANNED.search(t) or re.search(r"bodykey|nutrilite|artistry|espring|amway", t, re.I):
                errs.append(f"FB_PAGI '{tema}': kata ganti dilarang / nama produk")
    if set(FB_PAGI) != set(PAGI):
        errs.append("FB_PAGI & PAGI mesti ada tema yang sama")
    for tema, (teks, baris) in MALAM.items():
        if len(teks) > LIMIT_TH or len(baris) > 90:
            errs.append(f"MALAM '{tema}': teks / ayat poster terlalu panjang")
        for t in (teks, baris):
            if BANNED.search(t) or re.search(r"bodykey|nutrilite|artistry|espring|amway", t, re.I):
                errs.append(f"MALAM '{tema}': kata ganti dilarang / nama produk")
    if set(MALAM) != set(PAGI):
        errs.append("MALAM & PAGI mesti ada tema yang sama")
    for tema, (sapa, soalan, pilihan, huruf) in PAGI.items():
        if panjang_fb(sapa) > HAD_FB:
            errs.append(f"PAGI '{tema}': sapaan {panjang_fb(sapa)} aksara (> {HAD_FB})")
        if huruf not in HURUF[:len(pilihan)] or not 2 <= len(pilihan) <= 3:
            errs.append(f"PAGI '{tema}': jawapan / pilihan tidak sah")
        if len(kuiz_teks(soalan, pilihan)) > LIMIT_TH:
            errs.append(f"PAGI '{tema}': kuiz terlalu panjang")
        for t in [sapa, soalan] + pilihan:
            if BANNED.search(t) or re.search(r"bodykey|nutrilite|artistry|espring|amway", t, re.I):
                errs.append(f"PAGI '{tema}': kata ganti dilarang / nama produk: '{t[:40]}'")
    for day in DAYS:
        if day["d"] >= 20 and day["tema"] not in PAGI:
            errs.append(f"Hari {day['d']}: tiada sapaan & kuiz pagi (PAGI)")
        if day["d"] >= HARI_PINTU and day["tema"] not in PINTU:
            errs.append(f"Hari {day['d']}: tiada PINTU untuk tema '{day['tema']}'")
    for t in [x for v in PAGI.values() for x in v[:1]] + [x for v in MALAM.values() for x in v]:
        if re.search(r"selamat (pagi|malam)", t, re.I):
            errs.append(f"PAGI / MALAM: jangan tulis 'selamat pagi / malam': '{t[:40]}'")
    for t in list(_strings(BIO)) + list(_strings(KENALKAN)) + list(_strings(CERITA)):
        if BANNED.search(t):
            errs.append(f"PROFIL / CERITA: kata ganti dilarang dalam '{t[:40]}'")
    for c in CERITA:
        if len(c["teks"]) > LIMIT_TH:
            errs.append(f"CERITA {c['n']}: teks {len(c['teks'])} aksara (> {LIMIT_TH})")
        for i, t in enumerate(c["slaid"], 1):
            if len(t) > LIMIT_SLAID:
                errs.append(f"CERITA {c['n']}: slaid {i} terlalu panjang")
        if len(c["caption"]) > LIMIT_IG:
            errs.append(f"CERITA {c['n']}: caption terlalu panjang")
        if re.search(r"bodykey|nutrilite|artistry|espring|amway|RM ?\d|pendapatan|bebas kewangan|pencen", c["teks"] + c["caption"] + " ".join(c["slaid"]) + " ".join(b[2] for b in c["video"]), re.I):
            errs.append(f"CERITA {c['n']}: nama produk / syarikat atau dakwaan pendapatan dalam konten awam")
    for day in DAYS:
        tag = f"Hari {day['d']}"
        if day.get("produk", ("",))[0] not in PRODUK:
            errs.append(f"{tag}: perlu 'produk' (kunci dalam PRODUK)")
        if "video" in day:
            if len(day["teks"]) != len(JENIS_TEKS):
                errs.append(f"{tag}: perlu {len(JENIS_TEKS)} teks")
            for i, t in enumerate(day["teks"], 1):
                if len(t) > LIMIT_TH:
                    errs.append(f"{tag}: teks {i} = {len(t)} aksara (> {LIMIT_TH})")
            for i, t in enumerate(day["carousel"]["slaid"], 1):
                if len(t) > LIMIT_SLAID:
                    errs.append(f"{tag}: slaid {i} = {len(t)} aksara (> {LIMIT_SLAID})")
            for f in ("video", "carousel"):
                if len(day[f]["caption"]) > LIMIT_IG:
                    errs.append(f"{tag}: caption {f} terlalu panjang")
        if day["d"] in MG_FULL:
            mg = MG_FULL[day["d"]]
            if len(mg) != len(MG_INFO):
                errs.append(f"{tag}: perlu {len(MG_INFO)} video motion grafik dalam MG_FULL")
            for i, v in enumerate(mg, 1):
                if not 4 <= len(v["babak"]) <= 7:
                    errs.append(f"{tag}: motion grafik {i} perlu 4–7 babak")
                if len(v["caption"]) > LIMIT_IG:
                    errs.append(f"{tag}: caption motion grafik {i} terlalu panjang")
        elif day["d"] not in MG_PLAN:
            errs.append(f"{tag}: tiada motion grafik (MG_FULL) atau idea (MG_PLAN)")
        for t in list(_strings(day)) + list(_strings(MG_FULL.get(day["d"], []))) + list(_strings(MG_PLAN.get(day["d"], ()))):
            m = BANNED.search(t)
            if m:
                errs.append(f"{tag}: guna '{m.group(0)}' (guna Momyizz / korang)")
                break
    for m in MASALAH:
        for k, v in m.items():
            if isinstance(v, str):
                hit = BANNED.search(v)
                if hit:
                    errs.append(f"Masalah {m['n']} {k}: guna '{hit.group(0)}'")
            if k == "sumber":
                errs += [f"Masalah {m['n']}: sumber '{x}' tiada dalam SUMBER" for x in v if x not in SUMBER]
    return errs


def masalah_json():
    items = []
    for m in MASALAH:
        kunci = list(m["hari"]) + MASALAH_KUNCI.get(m["n"], [])
        hari = sorted({h for k in kunci for h in ASAL_KE_HARI.get(k, [])})
        items.append(dict(m, hari=hari, tarikh=[tarikh_hari(h) for h in hari]))
    return {"items": items, "cara": CARA_BETUL, "sumber": SUMBER}


def md_masalah():
    L = ["# 20 Masalah Paling Mendesak — Audiens Momyizz", "",
         "Audiens: **ibu bekerja / wanita Malaysia 25–45 tahun yang menjaga keluarga**. Disusun ikut kesanggupan membayar (paling tinggi dahulu).",
         "Dalam worksheet: tab **Tulis** → **20 Masalah audiens** → butang **Salin arahan untuk Claude** pada setiap masalah.", "",
         "> Peraturan: supplemen ialah pelengkap, bukan pengganti makanan atau ubat. Tiada dakwaan mencegah / merawat. "
         "Cadangan produk dan harga hanya di ruang tertutup (peraturan Amway Malaysia). Nama produk yang belum disahkan di amway.my ditanda PERLU SEMAK.", "",
         "## Cara betul ambil supplemen (siri konten umum)", ""]
    L += [f"- **{t}:** {d}" for t, d in CARA_BETUL]
    L += ["", "## Ringkasan", "", "| # | Masalah | Kategori | Kesanggupan bayar | Hari kalendar berkaitan |", "|---|---|---|---|---|"]
    for m in MASALAH:
        L += [f"| {m['n']} | {m['tajuk']} | {m['kat']} | {m['bayar']} | {', '.join(map(str, m['hari'])) or '-'} |"]
    L += [""]
    for m in MASALAH:
        L += [f"## {m['n']}. {m['tajuk']}", "",
              f"- **Apa mereka rasa:** {m['rasa']}",
              f"- **Apa yang dah dicuba:** {m['cuba']}",
              f"- **Kenapa masih gagal:** {m['gagal']}",
              f"- **Kesanggupan bayar:** {m['bayar']}",
              f"- **Fakta untuk konten:** {m['fakta']}",
              f"- **Cara betul (supplemen / gaya hidup):** {m['supp']}",
              f"- **Cadangan Nutrilite / Amway (ruang tertutup sahaja):** {m['nutrilite']}"]
        if m["sumber"]:
            L += ["- **Sumber:** " + "; ".join(SUMBER[x] for x in m["sumber"])]
        L += [""]
    return "\n".join(L)


TIPS_BULLET = re.compile(r"^\s*(✅|✓|•|🔹|[1-9]\ufe0f?\u20e3|Minggu \d+:)\s*")


def carousel_tips(teks):
    """Jana carousel tips daripada teks 17:30: tajuk -> 1 tips 1 slaid -> penutup."""
    baris = [x.strip() for x in teks.split("\n") if x.strip()]
    tajuk = baris[0].replace("💡", "").strip()
    tips, penutup = [], []
    for x in baris[1:]:
        if TIPS_BULLET.match(x):
            tips.append(TIPS_BULLET.sub(lambda m: (m.group(1) + " ") if m.group(1).startswith("Minggu") else "", x).strip())
        elif tips:
            penutup.append(x)
    kepala = re.sub(r"^tips\s+", "", tajuk, flags=re.I)
    slaid = [f"💡 TIPS\n{kepala.upper()}\n(Save untuk rujukan)"]
    slaid += [f"TIPS {i}\n{t}" for i, t in enumerate(tips[:6], 1)]
    slaid.append(("\n".join(penutup) + "\n\n" if penutup else "") + "Save & kongsi 💛\nFollow Momyizz untuk tips setiap hari")
    return {"tajuk": tajuk, "slaid": slaid, "caption": teks, "cukup": len(tips) >= 2}


def to_json():
    out = []
    for day in DAYS:
        bln, hb = bulan_hari(day["d"])
        d = {"d": day["d"], "ep": day["ep"], "tema": day["tema"], "tarikh": tarikh_hari(day["d"]), "bulan": bln, "hb": hb}
        k, masalah = day["produk"]
        nama, gambar, ks = PRODUK[k]
        d["produk"] = {"nama": nama, "gambar": gambar, "ks": ks, "masalah": masalah}
        if day["ep"] is None:
            d["siri"] = day.get("siri", "Siri trending: Tidur, Otak & Usus")
        if day["d"] in MG_FULL:
            mg = [{"masa": m, "jenis": j, "tajuk": v["tajuk"], "sticker": v["sticker"],
                   "babak": [list(b) for b in v["babak"]], "caption": v["caption"]}
                  for (m, j), v in zip(MG_INFO, MG_FULL[day["d"]])]
        else:
            mg = [{"masa": m, "jenis": j, "idea": x} for (m, j), x in zip(MG_INFO, MG_PLAN[day["d"]])]
        if "video" in day:
            v = day["video"]
            d["video"] = {"tajuk": v["tajuk"], "nota": v.get("nota", ""), "babak": [list(b) for b in v["babak"]], "caption": v["caption"]}
            d["carousel"] = day["carousel"]
            teks = list(day["teks"])
            jenis_s = None
            if day["d"] >= 8 and day["tema"] in SOALAN_AWAM:
                jenis_s, baru = SOALAN_AWAM[day["tema"]]
                if baru:
                    teks[1] = baru
            d["teks"] = [{"masa": m, "jenis": j, "t": t} for (m, j), t in zip(JENIS_TEKS, teks)]
            if jenis_s:
                d["teks"][1]["soalan"] = jenis_s
            d["ctips"] = carousel_tips(teks[2])
            if day["tema"] in PAGI and day["d"] >= 20:
                sapa, soalan, pilihan, huruf = PAGI[day["tema"]]
                d["pagi"] = {"sapaan": sapa, "kuiz": kuiz_teks(soalan, pilihan), "poster": poster_path("pagi", day["d"], "-9x16"), "poster_ig": poster_path("pagi", day["d"], "-1x1")}
                d["pagi"]["kuiz_fb"] = FB_PAGI[day["tema"]][0]
                d["malam"] = {"teks": MALAM[day["tema"]][0], "fb": MALAM[day["tema"]][1] + " 🌙", "poster": poster_path("malam", day["d"], "-9x16"), "poster_ig": poster_path("malam", day["d"], "-1x1")}
                info = re.sub(r"^Info ringkas:\s*", "", d["teks"][0]["t"])
                d["teks"][0]["t"] = jawapan_awal(pilihan, huruf) + info[:1].upper() + info[1:]
                d["teks"][0]["jenis"] = "Info: jawapan kuiz 10:00"
            if day["tema"] in FB_PENDEK:
                for i, t in zip(FB_INDEKS, FB_PENDEK[day["tema"]]):
                    d["teks"][i]["fb"] = t
            if d.get("pagi"):
                d["teks"][0]["fb"] = FB_PAGI[day["tema"]][1]  # 13:00 FB: jawapan kuiz ringkas
            if day.get("wa"):
                d["wa"] = dict(day["wa"], skrip=skrip_untuk(day["wa"].get("tajuk", "") + " " + day["wa"].get("t", "")))
            d["mg"] = mg
        else:
            vid, car, teks, wa = day["plan"]
            assert len(teks) == len(JENIS_TEKS), f"Hari {day['d']}: perlu {len(JENIS_TEKS)} idea teks"
            d["plan"] = {"mg": mg, "video": vid, "carousel": car, "teks": [{"masa": m, "jenis": j, "idea": t} for (m, j), t in zip(JENIS_TEKS, teks)], "wa": wa,
                         "wa_skrip": skrip_untuk(wa)}
            d["plan"]["teks"][1]["soalan"] = GILIR_AWAM[day["d"] % len(GILIR_AWAM)]
        tips = d["teks"][2]["t"] if "teks" in d else "[tampal teks tips 17:30 yang dijana Claude]"
        pt = pintu_json(day, tips)
        if pt:
            d["pintu"] = pt
        for c in CARIAN:
            if day["d"] == 19 + c["dis"]:
                kata, bahan = c["pintu"]
                d["tambahan"] = dict(c, babak=[list(b) for b in c["babak"]], baris=f"Nak {bahan}? Komen {kata}, Momyizz DM 💛")
        if day["d"] >= 20 and (day["d"] - 19) in PROMO:
            d["promo"] = dict(PROMO[day["d"] - 19], nota=PROMO_NOTA)
        th = threads_json(day)
        if th:
            d["threads"] = th
        out.append(d)
    return out


def video_text(v, onscreen=False):
    if onscreen:
        return "\n".join(b[2] for b in v["babak"])
    return "\n".join(f"{b[0]} | VISUAL: {b[1]} | TEKS/SUARA: {b[2]}" for b in v["babak"])


def carousel_text(c):
    return "\n\n".join(f"SLAID {i}\n{t}" for i, t in enumerate(c["slaid"], 1))


def judul(day):
    siri = day.get("siri", "Siri trending")
    ikon = "💆‍♀️" if "Facial" in siri else "🌸" if "Wanita" in siri else "🌿" if "Usus Sihat" in siri else "🔥"
    label = ("Episod " + str(day["ep"])) if day["ep"] else ikon + " " + siri
    return f"## Hari {day['d']} ({day['tarikh']}) · {label} · {day['tema']}"


def mg_md(g):
    if "idea" in g:
        return [f"### 🎞️ {g['masa']} · VIDEO MOTION GRAFIK ({g['jenis']}): idea", "",
                f"> {g['idea']} (skrip dijana dengan Claude: tab **Tulis** → **Salin arahan untuk Claude**)", ""]
    L = [f"### 🎞️ {g['masa']} · UNTUK VIDEO MOTION GRAFIK ({g['jenis']}): {g['tajuk']}", "",
         "> Bina dalam CapCut guna komponen `TEMPLATES/MOTION_GRAPHICS_KIT/KOMPONEN.md`. Tiada rakaman. "
         f"Sticker: {g['sticker']}.", "", "> 🏷️ Tanda nama **@empayarbiz_momyizz** WAJIB kelihatan sepanjang video (penjuru kanan atas, dalam safe zone).", "",
         "| Masa | Komponen kit | Teks atas skrin | Animasi |", "|---|---|---|---|"]
    L += [f"| {b[0]} | {b[1]} | {b[2].replace(chr(10), '<br>')} | {b[3]} |" for b in g["babak"]]
    return L + ["", "**Caption**", "", "```", g["caption"], "```", ""]


def produk_md(day):
    pr = day["produk"]
    return [f"> 🧩 **Produk penyelesai masalah:** {pr['nama']} · **Masalah:** {pr['masalah']}",
            f"> **Key selling:** {pr['ks']} · **Gambar:** `{pr['gambar']}`", ""]


def md_week1(days, minggu=1):
    d0, d1 = (minggu - 1) * 7 + 1, minggu * 7
    days = [d for d in days if d0 <= d["d"] <= d1]
    L = [f"# Kalendar Konten — Minggu {minggu}: Hari {d0}–{d1} ({tarikh_hari(d0)} – {tarikh_hari(d1)} 2026) (siap salin)", "",
         "Setiap hari satu topik: **🎥 1 video storytelling · 🎞️ 2 video motion grafik · 🖼️ 1 carousel · ✍️ 4 teks** (+ 💬 WhatsApp bila sesuai). Isi setiap konten berbeza.",
         "Dalam worksheet: tab **Tulis** untuk butang salin dan checklist.",
         "Sumber: `kalendar_data.py` (jangan edit fail ini terus; jalankan `python3 KALENDAR_PENULISAN/bina.py`).", ""]
    for day in days:
        if "video" not in day:
            continue
        v, c = day["video"], day["carousel"]
        L += [judul(day), ""] + produk_md(day)
        if day.get("pagi"):
            L += ["### 🌅 07:30 · AYAT POSITIF PAGI (Threads / Facebook latar warna + poster)", "", "```", day["pagi"]["sapaan"], "```", "",
                  "### ❓ 10:00 · KUIZ PAGI (Threads / Facebook) · jawapan dalam teks 13:00", "", "```", day["pagi"]["kuiz"], "```", "",
                  f"📘 *Versi FB latar warna* ({panjang_fb(day['pagi']['kuiz_fb'])} / {HAD_FB} aksara)", "", "```", day["pagi"]["kuiz_fb"], "```", ""]
            if day["pagi"].get("poster"):
                L += [f"![Poster ayat pagi](../{day['pagi']['poster']})", ""]
        L += [
              f"### 🎥 09:00 TikTok · 18:30 Reels & FB · UNTUK VIDEO STORYTELLING (Flow AI): {v['tajuk']}", "",
              "> Salin skrip ini ke CapCut / Flow untuk edit video.", "", "> 🏷️ Tanda nama **@empayarbiz_momyizz** WAJIB kelihatan sepanjang video (penjuru kanan atas, dalam safe zone).", ""]
        if v["nota"]:
            L += [f"> {v['nota']}", ""]
        L += ["| Masa | Visual | Teks atas skrin / suara |", "|---|---|---|"]
        L += [f"| {b[0]} | {b[1]} | {b[2]} |" for b in v["babak"]]
        L += ["", "**Caption video**", "", "```", v["caption"], "```", ""]
        for g in day["mg"]:
            L += mg_md(g)
        L += [
              f"### 🖼️ 12:30 · UNTUK CAROUSEL (Instagram / Facebook): {c['tajuk']}", "",
              "> Salin teks setiap slaid ke Canva / CapCut untuk edit carousel.", ""]
        for i, t in enumerate(c["slaid"], 1):
            L += [f"**Slaid {i}**", "", "```", t, "```", ""]
        L += ["**Caption carousel**", "", "```", c["caption"], "```", "",
              "### ✍️ TEKS SAHAJA (Threads / Facebook) — salin & post terus", ""]
        for t in day["teks"]:
            L += [f"**{t['masa']} · {t['jenis']}** ({len(t['t'])} / 500 aksara)", "", "```", t["t"], "```", ""]
            if t.get("fb"):
                L += [f"📘 *Versi FB latar warna* ({panjang_fb(t['fb'])} / {HAD_FB} aksara)", "", "```", t["fb"], "```", ""]
        if day.get("ctips"):
            ct = day["ctips"]
            L += [f"### 🖼️ 17:30 · UNTUK CAROUSEL TIPS (Instagram / Facebook): {ct['tajuk']}", "",
                  "> Tips yang sama dalam bentuk gambar: satu tips satu slaid, letak gambar / ikon sebenar untuk setiap tips. Caption = teks tips 17:30 di atas.", ""]
            for i, t in enumerate(ct["slaid"], 1):
                L += [f"**Slaid {i}**", "", "```", t, "```", ""]
        if day.get("wa"):
            w = day["wa"]
            L += [f"### 💬 WhatsApp / group tertutup: {w['tajuk']}", "", f"> {w['nota']}", "", "```", w["t"], "```", ""]
        if day.get("malam"):
            L += ["### 🌙 22:00 · PENUTUP MALAM (Threads / Facebook + poster)", "", "```", day["malam"]["teks"], "```", "",
                  f"📘 *Versi FB latar warna* ({panjang_fb(day['malam']['fb'])} / {HAD_FB} aksara)", "", "```", day["malam"]["fb"], "```", ""]
            if day["malam"].get("poster"):
                L += [f"![Poster penutup malam](../{day['malam']['poster']})", ""]
        if day.get("tambahan"):
            c = day["tambahan"]
            L += [f"### ➕ 12:00 · POST TAMBAHAN: Siri carian 'Cara ambil supplemen yang betul' Part {c['part']}: {c['tajuk']}", "",
                  "> TikTok dulu (waktu aktif 9 pg – 1 tgh), kemudian Reels & FB. Rakam dengan muka Momyizz + produk di tangan (nama produk tak disebut).", "",
                  f"**Tulisan atas skrin 3 saat pertama (kata carian):** {c['hook']}", "", f"**Kata kunci carian:** {', '.join(c['kata'])}", "",
                  "| Masa | Visual | Teks atas skrin / suara |", "|---|---|---|"]
            L += [f"| {b[0]} | {b[1]} | {b[2]} |" for b in c["babak"]]
            L += ["", "**Caption**", "", "```", c["caption"], "```", ""]
            if c.get("wa"):
                L += [f"> 💬 Bila prospek DM: {c['wa']}", ""]
        if day.get("promo"):
            pr = day["promo"]
            L += [f"### 🎁 PROMO DISEMBER (ruang tertutup): {pr['tajuk']}", "", f"> {pr['nota']}", "", f"> Mekanisme: {pr['mekanisme']}", "",
                  "**Mesej WhatsApp / broadcast**", "", "```", pr["wa"], "```", "", "**Status WhatsApp / Close Friends**", "", "```", pr["status"], "```", ""]
        L += pintu_md(day)
        L += ["**Checklist hari ini**", "",
              "- [ ] 🎥 Video storytelling: TikTok · Reels"] + [f"- [ ] 🎞️ Motion grafik {g['jenis']}: TikTok · Reels" for g in day["mg"]] + (["- [ ] 🖼️ Carousel tips 18:30: Instagram · Facebook"] if day.get("ctips") else []) + [
              "- [ ] 🖼️ Carousel: Instagram · Facebook"]
        if day.get("pagi"):
            L += ["- [ ] 🌅 07:30 Ayat positif pagi + poster: Threads · Facebook", "- [ ] ❓ 10:00 Kuiz pagi: Threads · Facebook",
                  "- [ ] 🌙 22:00 Penutup malam + poster: Threads · Facebook"]
        L += [f"- [ ] ✍️ {t['masa']} {t['jenis']}: Threads · Facebook" for t in day["teks"]]
        if day.get("wa"):
            L += ["- [ ] 💬 WhatsApp / group tertutup"]
        L += [""]
    return "\n".join(L)


def pintu_md(day):
    pt = day.get("pintu")
    if not pt:
        return []
    L = [f"### 🚪 PINTU DM: komen {pt['kata']}", "",
         "> Satu pintu untuk semua platform. Orang yang komen = prospek: balas dalam 1 jam pertama.", "",
         "**Baris pintu** (tambah di hujung teks 15:00 dan caption video / carousel)", "", "```", pt["baris"], "```", "",
         "**Hujung video TikTok (3 saat terakhir) + poll IG Stories**", "", "```", pt["akhir"], "```", "",
         "**Komen pin TikTok** (komen sendiri, kemudian pin)", "", "```", pt["pin"], "```", "",
         "**IG / FB Stories 20:30 (3 bingkai)**", ""]
    L += [f"{i}. {x}" for i, x in enumerate(pt["stories"], 1)]
    return L + ["", "**Templat balasan DM**", "", "```", pt["dm"], "```", ""]


def profil_json():
    cerita = []
    for c in CERITA:
        kata, bahan = c["pintu"]
        cerita.append(dict(c, video=[list(b) for b in c["video"]], kata=kata, bahan=bahan,
                           baris=f"Nak {bahan}? Komen {kata}, Momyizz DM 💛"))
    return {"bio": BIO, "cerita": cerita}


def md_cerita():
    L = ["# Siri Cerita Momyizz (personal branding, 5 post)", "",
         "Formula: satu misi jelas · kehidupan dulu, bisnes kemudian · 'kenapa mula' dari masalah sebenar · tiada dakwaan pendapatan / gaya hidup.",
         "Isi setiap **[ ... ]** dengan fakta sebenar sebelum post. Post 5: Threads / IG / FB sahaja (bukan TikTok). Worksheet: tab **Tulis → Profil & bio**.", "",
         "## Bio", ""]
    for k, v in BIO.items():
        L += [f"**{k}**", "", "```", v, "```", ""]
    for c in CERITA:
        kata, bahan = c["pintu"]
        L += [f"## Post {c['n']}: {c['tajuk']}", "", f"> 📅 {c['bila']} · {c['platform']}", "", f"> {c['nota']}", "",
              "### 🎥 Video", "", "| Masa | Visual | Teks atas skrin / suara |", "|---|---|---|"]
        L += [f"| {b[0]} | {b[1]} | {b[2]} |" for b in c["video"]]
        L += ["", "### 🖼️ Carousel", ""]
        for i, t in enumerate(c["slaid"], 1):
            L += [f"**Slaid {i}**", "", "```", t, "```", ""]
        L += ["### ✍️ Teks Threads / Facebook", "", "```", c["teks"], "```", "", "### Caption (TikTok / Reels / IG / FB)", "", "```", c["caption"], "```", "",
              f"### 🚪 Pintu DM: komen {kata}", "", "```", f"Nak {bahan}? Komen {kata}, Momyizz DM 💛", "```", "", "**Templat balasan DM**", "", "```", c["dm"], "```", ""]
    return "\n".join(L)


def md_promo():
    L = ["# Promo Amway Disember 2026 dalam kalendar (ruang tertutup)", "", PROMO_NOTA, "",
         "Sasaran ~20% konten Disember berunsur promosi: 6 daripada 29 hari (3–31 Dis), dipadankan dengan topik hari itu. "
         "Post awam hari itu kekal ilmu + pintu DM; promo dihantar di WhatsApp / status / Close Friends.", "",
         "| Tarikh | Topik hari | Promo |", "|---|---|---|"]
    for day in DAYS:
        if day["d"] >= 20 and (day["d"] - 19) in PROMO:
            L += [f"| {tarikh_hari(day['d'])} | {day['tema']} | {PROMO[day['d'] - 19]['tajuk']} |"]
    L += ["", "## Promo lain bulan ni (guna bila prospek bertanya)", ""] + [f"- {x}" for x in PROMO_LAIN]
    return "\n".join(L) + "\n"


def plan_range(days):
    ds = [d["d"] for d in days if "plan" in d]
    return (min(ds), max(ds)) if ds else None


def md_plan(days):
    a, b = plan_range(days)
    L = [f"# Kalendar Konten — Hari {a} hingga {b} ({tarikh_hari(a)} – {tarikh_hari(b)} 2026) (rancangan)", "",
         "Format sama seperti fail MINGGU_*: 🎥 video storytelling · 🎞️ 2 motion grafik · 🖼️ carousel · ✍️ 4 teks (+ 💬 WhatsApp).",
         "Teks penuh dijana dengan Claude: tab **Tulis** → pilih hari → **Salin arahan untuk Claude** → tampal dalam Claude Project.", ""]
    for day in days:
        if "plan" not in day:
            continue
        p = day["plan"]
        L += [judul(day), ""] + produk_md(day) + [
              f"- 🎥 **Video storytelling (09:00 TikTok · 18:30 Reels & FB, Flow AI):** {p['video']}"]
        L += [f"- 🎞️ **Motion grafik {g['masa']} · {g['jenis']}:** {g['idea']}" for g in p["mg"]]
        L += [
              f"- 🖼️ **Carousel (12:30):** {p['carousel']}"]
        L += [f"- ✍️ **Teks {t['masa']} · {t['jenis']}:** {t['idea']}" for t in p["teks"]]
        if p["wa"]:
            L += [f"- 💬 **WhatsApp tertutup:** {p['wa']}"]
        if day.get("pintu"):
            pt = day["pintu"]
            L += [f"- 🚪 **Pintu DM:** komen **{pt['kata']}** → {pt['bahan']} · soalan A/B: {pt['akhir']}"]
        L += [""]
    return "\n".join(L)


def weeks_full(days):
    return sorted({(d["d"] - 1) // 7 + 1 for d in days if "video" in d})


def md_index(days):
    L = ["# Kalendar Konten Momyizz: November & Disember 2026", "",
         "Satu kalendar berterusan: **Hari 1 = 12 Nov 2026**. November = Hari 1–19 (12–30 Nov). **Disember = Hari 20–50 (1–31 Dis).**", "",
         "- **November:** fokus BodyKey Nutritious Meal Shake formula baharu (perisa pisang) + 🔥 siri trending Tidur, Otak & Usus (semakan podcast: `PODCAST_SEMAKAN.md`).",
         "- **Disember (selang-seli, disusun semula 30 Nov):** hari **ganjil** (1, 3, 5 … 31 Dis) = 💆‍♀️ Siri Kulit & Facial Spa di Rumah (promosi slot facial, produk ARTISTRY Skin Nutrition; pintu DM 'SLOT'). Hari **genap** = 🔥 siri trending, 🌿 Siri Usus Sihat, kemudian 🌸 Siri Wanita Sihat (22–30 Dis).",
         "- Facial: semua 16 hari siap salin. Isi **[tempoh] [kawasan] [tarikh / masa]** dengan maklumat sebenar. Tiada janji cerah / hilang jerawat, tiada harga dalam teks awam.",
         "- Konten November yang belum digunakan dipindah ke Januari 2027 (`JANUARI_NANTI` dalam `kalendar_data.py`).",
         "- Konten November yang belum ditick: worksheet tab **Tulis** → **Disember** senaraikan, boleh ganti mana-mana hari Disember.", "",
         "| Fail | Isi |", "|---|---|",
         *[f"| `MINGGU_{w}.md` | Hari {(w-1)*7+1}–{w*7}: skrip video, teks carousel, 4 teks, WhatsApp + checklist |" for w in weeks_full(days)],
         *([f"| `HARI_{plan_range(days)[0]:02d}-{plan_range(days)[1]:02d}.md` | Hari {plan_range(days)[0]}–{plan_range(days)[1]}: rancangan setiap konten |"] if plan_range(days) else []),
         "| `PODCAST_SEMAKAN.md` | Semakan dakwaan podcast tidur & otak (sumber siri trending) |",
         "| `MASALAH_AUDIENS.md` | 20 masalah audiens: rasa, dah cuba, kenapa gagal, cara betul supplemen, cadangan Nutrilite |",
         "| `masalah_data.py` | Sumber data 20 masalah |",
         "| `kalendar_data.py` | Sumber data kalendar (edit di sini) |",
         "| `bina.py` | Semak had aksara dan gaya, jana Markdown, kemas kini worksheet |", "",
         "## Agihan sehari (satu topik, isi berbeza)", "",
         "| Masa | Konten | Untuk | Salin ke |", "|---|---|---|---|",
         "| 07:30 | 🌅 Ayat positif pagi + poster (untuk semua, tanpa jualan) | Threads · Facebook (latar warna) | Post terus |",
         "| 10:00 | ❓ Kuiz pagi (jawapan dalam teks 13:00) | Threads · Facebook | Post terus |",
         "| 09:00 · 18:30 | 🎥 Video storytelling | TikTok pagi · Reels & FB malam | Flow (video AI) + CapCut |",
         "| 11:00 | 🎞️ Video motion grafik: tips | TikTok · Reels · FB | CapCut + Motion Graphics Kit |",
         "| 19:30 | 🎞️ Video motion grafik: masalah → penyelesaian | TikTok · Reels · FB | CapCut + Motion Graphics Kit |",
         "| 12:30 | 🖼️ Carousel | TikTok (photo mode) · Instagram · Facebook | Canva / CapCut (edit carousel) |",
         "| 13:00 | ✍️ Teks: info ringkas (Disember: mula dengan jawapan kuiz 10:00) | Threads · Facebook | Post terus |",
         "| 15:00 | ✍️ Teks: pertanyaan + pintu DM | Threads · Facebook | Post terus |",
         "| 17:30 | ✍️ Teks: tips praktikal | Threads · Facebook | Post terus |",
         "| 21:00 | ✍️ Teks: info penting / alert | Threads · Facebook | Post terus |",
         "| 20:30 | 📱 IG / FB Stories 3 bingkai (poll · di sebalik tabir · kotak soalan) | Instagram · Facebook | Sticker dalam app |",
         "| 22:00 | 🌙 Penutup malam + poster (kata-kata penenang, semangat esok) | Threads · Facebook | Post terus |",
         "| Bila sesuai | 💬 Hard-sell | WhatsApp / group tertutup | Hantar terus |", "",
         "**🚪 Pintu DM (mulai Hari 15):** setiap hari ada kata kunci komen, komen pin TikTok, soalan A/B hujung video, 3 bingkai Stories dan templat balasan DM. "
         "Insight & jadual setiap platform: `INSIGHT_PLATFORM.md`.", "",
         "Produk boleh kelihatan dalam video / gambar, tetapi nama produk tidak disebut dalam sari kata, voiceover, caption atau teks awam (`AMWAY_BRAND/BRAND.md`).", "",
         "Setiap hari ada **satu produk penyelesai masalah** (key selling: `AMWAY_BRAND/KEY_SELLING.md`).", "",
         "| Hari | Tarikh | Episod | Tema | Produk | WhatsApp | Status |", "|---|---|---|---|---|---|---|"]
    for day in days:
        wa = "✓" if (day.get("wa") or (day.get("plan") or {}).get("wa")) else ""
        ikon = "💆‍♀️" if "Facial" in day.get("siri", "") else "🌸" if "Wanita" in day.get("siri", "") else "🌿" if "Usus Sihat" in day.get("siri", "") else "🔥"
        L += [f"| {day['d']} | {day['tarikh']} | {day['ep'] or ikon} | {day['tema']} | {day['produk']['nama']} | {wa} | {'Siap salin' if 'video' in day else 'Rancangan'} |"]
    return "\n".join(L) + "\n"


def inject(data):
    blocks = {
        "WRITE_PLAN": "const WRITE_PLAN=" + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";",
        "MASALAH": "const MASALAH=" + json.dumps(masalah_json(), ensure_ascii=False, separators=(",", ":")) + ";",
        "SOALAN": "const SOALAN=" + json.dumps(soalan_json(), ensure_ascii=False, separators=(",", ":")) + ";",
        "PROFIL": "const PROFIL=" + json.dumps(profil_json(), ensure_ascii=False, separators=(",", ":")) + ";",
    }
    for name in ("momyizz-planner.html", "index.html"):
        p = os.path.join(ROOT, name)
        s = open(p, encoding="utf-8").read()
        for key, js in blocks.items():
            a, b = f"/*{key}_START*/", f"/*{key}_END*/"
            if a not in s:
                raise SystemExit(f"Penanda {a} tiada dalam {name}")
            i, j = s.index(a) + len(a), s.index(b)
            s = s[:i] + js + s[j:]
        open(p, "w", encoding="utf-8").write(s)


LARANGAN = re.compile(r"percuma|\bfree\b|\bRM\s?[\d\[]|\bRM\b", re.I)


def semak_larangan(obj, path, errs):
    if isinstance(obj, str):
        m = LARANGAN.search(obj)
        if m:
            errs.append(f"{path}: perkataan dilarang '{m.group(0)}' (tiada 'percuma/free' dan tiada harga RM)")
    elif isinstance(obj, dict):
        for k, v in obj.items():
            if k not in ("gambar", "img", "poster"):
                semak_larangan(v, f"{path}.{k}", errs)
    elif isinstance(obj, (list, tuple)):
        for i, v in enumerate(obj):
            semak_larangan(v, f"{path}[{i}]", errs)


if __name__ == "__main__":
    errs = check()
    for d in to_json():
        semak_larangan(d, f"Hari {d['d']}", errs)
    semak_larangan(soalan_json(), "SKRIP", errs)
    semak_larangan(masalah_json(), "MASALAH", errs)
    semak_larangan(profil_json(), "PROFIL", errs)
    if errs:
        print("RALAT:\n  " + "\n  ".join(errs))
        sys.exit(1)
    data = to_json()
    import glob
    for old in glob.glob(os.path.join(HERE, "MINGGU_*.md")) + glob.glob(os.path.join(HERE, "HARI_*.md")):
        os.remove(old)
    for w in weeks_full(data):
        open(os.path.join(HERE, f"MINGGU_{w}.md"), "w", encoding="utf-8").write(md_week1(data, w))
    pr = plan_range(data)
    if pr:
        open(os.path.join(HERE, f"HARI_{pr[0]:02d}-{pr[1]:02d}.md"), "w", encoding="utf-8").write(md_plan(data))
    open(os.path.join(HERE, "README.md"), "w", encoding="utf-8").write(md_index(data))
    open(os.path.join(HERE, "MASALAH_AUDIENS.md"), "w", encoding="utf-8").write(md_masalah())
    open(os.path.join(HERE, "SKRIP_PROSPEK.md"), "w", encoding="utf-8").write(md_skrip())
    open(os.path.join(HERE, "CERITA_MOMYIZZ.md"), "w", encoding="utf-8").write(md_cerita())
    open(os.path.join(HERE, "PROMO_DISEMBER.md"), "w", encoding="utf-8").write(md_promo())
    tulis_threads10()
    poster_data(DAYS)
    inject(data)
    # Ujian sintaks JavaScript worksheet (jika Node ada)
    import shutil, subprocess, tempfile
    if shutil.which("node"):
        src = open(os.path.join(ROOT, "momyizz-planner.html"), encoding="utf-8").read()
        js = "\n".join(re.findall(r"<script(?![^>]*src)[^>]*>(.*?)</script>", src, re.S))
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as f:
            f.write(js)
        r = subprocess.run(["node", "--check", f.name], capture_output=True, text=True)
        os.unlink(f.name)
        if r.returncode != 0:
            print("RALAT SINTAKS JavaScript dalam worksheet:\n" + r.stderr[:800])
            sys.exit(1)
    n = sum(1 for d in data if "video" in d)
    print(f"OK: {len(data)} hari, {n} hari siap salin. Markdown dan worksheet dikemas kini.")
