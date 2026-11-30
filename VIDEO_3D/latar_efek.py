#!/usr/bin/env python3
"""Tukar gambar latar (CC0, WordPress Photo Directory) kepada efek lakaran pensel warna (pagi) atau kartun (malam).

Guna: python3 VIDEO_3D/latar_efek.py
Input : VIDEO_3D/latar_asal/<nama>.jpg (lihat LATAR di bawah; dimuat turun jika tiada)
Output: VIDEO_3D/latar/<nama>.jpg, 1080x1350
"""
import os, subprocess, sys
import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
LATAR = {
    # nama: (url gambar penuh, halaman sumber CC0, efek)
    "pagi-1": ("https://pd.w.org/2026/05/9806a11d360e98948.51010169.jpg", "https://wordpress.org/photos/photo/9806a11d36/", "pensel"),  # A peaceful morning view with a cup of coffee.
    "pagi-2": ("https://pd.w.org/2026/10/1336adf52d1699a74.45023755.jpg", "https://wordpress.org/photos/photo/1336adf52d/", "pensel"),  # Golden sunrise over misty mountain ridges and a lush hillside, framed 
    "pagi-3": ("https://pd.w.org/2026/11/2976ae9829e6be817.79240651.jpg", "https://wordpress.org/photos/photo/2976ae9829/", "pensel"),  # A white cup of hot milk tea is placed beside a small green indoor plan
    "pagi-4": ("https://pd.w.org/2026/08/4656a8c7e2a7d30c1.97079115.jpg", "https://wordpress.org/photos/photo/4656a8c7e2/", "pensel"),  # A peaceful sunrise over calm water, with green leaves in the foregroun
    "pagi-5": ("https://pd.w.org/2026/11/3816b08beedbf2627.75507742.jpeg", "https://wordpress.org/photos/photo/3816b08bee/", "pensel"),  # Lavender-purple morning glory flowers blooming among green leaves
    "pagi-6": ("https://pd.w.org/2026/10/3996acf821c6d4e43.25484968.jpeg", "https://wordpress.org/photos/photo/3996acf821/", "pensel"),  # A dark blue cup of black coffee beside a glass jar of coffee beans on 
    "malam-1": ("https://pd.w.org/2026/11/3036ae9774e905a42.42260747.jpg", "https://wordpress.org/photos/photo/3036ae9774/", "kartun"),  # A bright crescent moon glows in a deep black night sky, with a single 
    "malam-2": ("https://pd.w.org/2026/11/8026aebbc4f1f70c9.84502457.jpg", "https://wordpress.org/photos/photo/8026aebbc4/", "kartun"),  # A thin crescent moon in a deep blue twilight sky above bare trees, sno
    "malam-3": ("https://pd.w.org/2026/11/5856af2a45461dd53.66927082.jpg", "https://wordpress.org/photos/photo/5856af2a45/", "kartun"),  # A full moon glowing through swirling clouds over a quiet lake at night
    "malam-4": ("https://pd.w.org/2026/07/6026a60578c3009c9.20611576.jpg", "https://wordpress.org/photos/photo/6026a60578/", "kartun"),  # Moonlight reflects off the calm water of a river where two wooden boat
    "malam-5": ("https://pd.w.org/2026/06/9066a3bafb4abafd0.24617453.jpg", "https://wordpress.org/photos/photo/9066a3bafb/", "kartun"),  # Snow capped mountains under a starry night sky
    "malam-6": ("https://pd.w.org/2026/09/316aa80d4df10248.93801868.jpg", "https://wordpress.org/photos/photo/316aa80d4d/", "kartun"),  # Calm ocean at dusk with a crescent moon, rocky coastline, and distant 
}


def cover(img, w=1080, h=1350):
    ih, iw = img.shape[:2]
    s = max(w / iw, h / ih)
    img = cv2.resize(img, (int(iw * s + .5), int(ih * s + .5)), interpolation=cv2.INTER_AREA)
    ih, iw = img.shape[:2]
    x, y = (iw - w) // 2, (ih - h) // 2
    return img[y:y + h, x:x + w]


def pensel(img):
    """Lakaran pensel warna: warna pastel atas kertas + garisan pensel + lorekan halus."""
    soft = cv2.edgePreservingFilter(img, flags=1, sigma_s=80, sigma_r=0.5)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(255 - gray, (0, 0), 10)
    sketch = cv2.divide(gray, 255 - blur, scale=256).astype(np.float32) / 255.0
    sketch = np.clip(sketch, 0, 1) ** 2.2                                    # garisan lebih tebal
    hsv = cv2.cvtColor(soft, cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv[..., 1] *= 0.62
    hsv[..., 2] = hsv[..., 2] * 0.6 + 255 * 0.4                              # pastel, macam kertas
    col = cv2.cvtColor(np.clip(hsv, 0, 255).astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32)
    h, w = gray.shape
    yy, xx = np.mgrid[0:h, 0:w]
    hatch = 1 - 0.07 * ((np.sin((xx + yy) * 0.9) > 0.6).astype(np.float32))   # lorekan pensel pepenjuru
    dark = (gray < 110).astype(np.float32)
    hatch = 1 - (1 - hatch) * (0.4 + 0.6 * dark)
    out = col * sketch[..., None] * hatch[..., None]
    rng = np.random.default_rng(7)
    paper = rng.normal(0, 7, (h, w)).astype(np.float32)
    paper = cv2.GaussianBlur(paper, (0, 0), 0.8)[..., None]
    return np.clip(out + paper, 0, 255).astype(np.uint8)


def kartun(img):
    """Kartun lembut: warna rata + garisan gelap nipis, sesuai untuk langit malam."""
    small = cv2.pyrDown(cv2.pyrDown(img))
    for _ in range(6):
        small = cv2.bilateralFilter(small, 9, 30, 7)
    smooth = cv2.resize(small, (img.shape[1], img.shape[0]), interpolation=cv2.INTER_CUBIC)
    z = smooth.reshape(-1, 3).astype(np.float32)
    crit = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 15, 1.0)
    cv2.setRNGSeed(3)
    _, lab, cen = cv2.kmeans(z, 12, None, crit, 2, cv2.KMEANS_PP_CENTERS)
    q = cen[lab.flatten()].reshape(img.shape).astype(np.uint8)
    q = cv2.medianBlur(q, 7)
    edge = cv2.Canny(cv2.GaussianBlur(cv2.cvtColor(q, cv2.COLOR_BGR2GRAY), (5, 5), 0), 20, 60)
    edge = cv2.dilate(edge, np.ones((2, 2), np.uint8))
    out = q.copy()
    out[edge > 0] = (out[edge > 0] * 0.45).astype(np.uint8)
    return out


def main():
    asal = os.path.join(HERE, "latar_asal"); hasil = os.path.join(HERE, "latar")
    os.makedirs(asal, exist_ok=True); os.makedirs(hasil, exist_ok=True)
    for nama, (url, halaman, efek) in LATAR.items():
        fn = os.path.join(asal, nama + ".jpg")
        if not os.path.exists(fn):
            subprocess.run(["curl", "-s", "--max-time", "60", "-o", fn, url], check=True)
        img = cv2.imread(fn)
        img = cover(img)
        img = pensel(img) if efek == "pensel" else kartun(img)
        cv2.imwrite(os.path.join(hasil, nama + ".jpg"), img, [cv2.IMWRITE_JPEG_QUALITY, 88])
        print(nama, efek)


if __name__ == "__main__":
    main()
