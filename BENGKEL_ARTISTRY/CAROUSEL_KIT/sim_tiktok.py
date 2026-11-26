"""Simulasi slaid TikTok atas skrin telefon (diukur dari screenshot pengguna, 26 Nov 2026).

Guna: python3 BENGKEL_ARTISTRY/CAROUSEL_KIT/sim_tiktok.py <folder_slaid_tiktok> <output.jpg>
Kawasan merah / kelabu = ditutup UI TikTok. Teks mesti berada di luar kawasan itu.
"""
import glob
import sys

from PIL import Image, ImageDraw


def sim(path):
    im = Image.open(path)
    s = 0.89
    im = im.resize((int(1080 * s), int(1920 * s)))
    scr = Image.new('RGB', (909, 2000), '#111')
    scr.paste(im, (-26, -158))
    d = ImageDraw.Draw(scr, 'RGBA')
    d.rectangle([0, 1280, 909, 2000], fill=(17, 17, 17, 255))          # panel caption legap
    d.rectangle([0, 0, 909, 90], fill=(0, 0, 0, 150))                   # bar status
    d.rounded_rectangle([140, 112, 870, 200], 20, fill=(0, 0, 0, 110), outline='white', width=3)  # bar carian
    d.rectangle([780, 780, 900, 1600], fill=(255, 0, 0, 70))            # butang kanan
    d.rectangle([20, 1110, 560, 1250], fill=(255, 0, 0, 70))            # titik slaid + chip
    return scr


files = sorted(glob.glob(sys.argv[1] + '/*.png'), key=lambda f: int(f.rsplit('_', 1)[1].split('.')[0]))
out = Image.new('RGB', (len(files) * 250 + 10 * (len(files) + 1), 570), '#888')
for k, f in enumerate(files):
    out.paste(sim(f).resize((250, 550)), (10 + k * 260, 10))
out.save(sys.argv[2], quality=85)
print(sys.argv[2])
