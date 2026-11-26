"""Bina preview.html (3 saiz + muat turun + caption Salin + status posting + checklist).

Guna: python3 BENGKEL_ARTISTRY/CAROUSEL_KIT/preview.py <folder_carousel>
Folder mesti ada caption.json:
  {"title", "h1", "prefix", "n", "caps": [{"p", "max", "t"}], "list": {"kumpulan": ["..."]}}
"""
import json
import os
import sys

K = os.path.dirname(os.path.abspath(__file__))
D = os.path.abspath(sys.argv[1])
c = json.load(open(f"{D}/caption.json"))
imgs = {f: [f"{f}/{c['prefix']}_{f}_{i}.png" for i in range(1, c['n'] + 1)] for f in ("1x1", "ig", "tiktok")}
h = open(f"{K}/preview_template.html").read()
h = h.replace("__TITLE__", c["title"]).replace("__H1__", c["h1"]).replace("__PREFIX__", c["prefix"])
h = h.replace("__IMGS__", json.dumps(imgs))
h = h.replace("__CAPS__", json.dumps(c["caps"], ensure_ascii=False))
h = h.replace("__LIST__", json.dumps(c["list"], ensure_ascii=False))
open(f"{D}/preview.html", "w").write(h)
print(f"{D}/preview.html")
