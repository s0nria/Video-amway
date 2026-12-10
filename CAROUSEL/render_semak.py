"""Render carousel IG (1080x1350) + TikTok (1080x1440) dan semak ayat + icon dalam frame selamat.
Guna: python3 render_semak.py   (dari folder yang ada templat.html dan a/)
GAGAL = ubah susun atur, jangan hantar. Angka: [kiri, atas, kanan, bawah, jarak teks ke icon]."""
import os, sys
from playwright.sync_api import sync_playwright
N=['cover','telur-roti-gandum','oat-pisang','telur-dadar-sayur','roti-sardin','bubur-nasi','tirosina','dopamin','sumber-lain','penutup']
gagal=0
with sync_playwright() as p:
    b=p.chromium.launch()
    for k,h,lim in(('IG',1350,1060),('TikTok',1440,1140)):
        g=b.new_page(viewport=dict(width=1080,height=h))
        for i,n in enumerate(N):
            g.goto(f'file://{os.getcwd()}/templat.html?n={i}&h={h}');g.evaluate('document.fonts.ready');g.wait_for_selector('.main');g.evaluate('Promise.all([...document.images].map(i=>i.decode()))')
            q=g.evaluate('''()=>{let o=[9999,9999,0,0];const ad=r=>{if(r.width)o=[Math.min(o[0],r.left),Math.min(o[1],r.top),Math.max(o[2],r.right),Math.max(o[3],r.bottom)]};const R=document.createRange(),tw=document.createTreeWalker(document.querySelector('.col'),4);while(tw.nextNode()){R.selectNodeContents(tw.currentNode);for(const r of R.getClientRects())ad(r)}document.querySelectorAll('.card,.chip,.src,.im,.pg').forEach(e=>ad(e.getBoundingClientRect()));const c=document.querySelector('.col').getBoundingClientRect().bottom,m=Math.min(...[...document.querySelectorAll('.im')].map(e=>e.getBoundingClientRect().top));return [...o,m-c].map(Math.round)}''')
            ok=q[0]>=100 and q[1]>=165 and q[2]<=920 and q[3]<=lim and q[4]>=0
            gagal+=not ok
            print(k,i+1,'LULUS' if ok else 'GAGAL',q)
            g.screenshot(path=f'{k}-{i+1:02d}-{n}.png')
sys.exit(1 if gagal else 0)
